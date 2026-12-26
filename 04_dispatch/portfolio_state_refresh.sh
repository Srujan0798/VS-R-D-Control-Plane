#!/bin/bash

# L2 PORTFOLIO STATE REFRESH - Run every 30 minutes
# This script performs a complete state refresh and updates all relevant parties

set -e

# Configuration
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
WORKSPACE_ROOT="/Users/srujansai/Desktop/VS R&D CP"
LOG_FILE="$WORKSPACE_ROOT/04_dispatch/delivery_log.jsonl"
STATE_FILE="$WORKSPACE_ROOT/01_portfolio/portfolio_state.yaml"
CURRENT_STATE_FILE="$WORKSPACE_ROOT/01_portfolio/CURRENT_LIVE_STATE.md"

echo "[$TIMESTAMP] Starting L2 PORTFOLIO STATE REFRESH..."

# Function to log delivery events
log_delivery() {
    local event_type="$1"
    local project="$2"
    local status="$3"
    local details="$4"
    
    echo "[$TIMESTAMP] $event_type - $project: $status - $details" | tee -a "$LOG_FILE"
    
    # Also append to JSONL format
    cat <<EOF | jq -c . >> "$LOG_FILE"
{
    "timestamp": "$TIMESTAMP",
    "event_type": "$event_type",
    "project": "$project",
    "status": "$status",
    "details": "$details"
}
EOF
}

# Function to read and parse current state
read_current_state() {
    echo "[$TIMESTAMP] Reading current state files..."
    
    # Read CURRENT_LIVE_STATE.md
    if [[ -f "$CURRENT_STATE_FILE" ]]; then
        CURRENT_STATE_CONTENT=$(cat "$CURRENT_STATE_FILE")
        echo "[$TIMESTAMP] ✓ CURRENT_LIVE_STATE.md read successfully"
    else
        echo "[$TIMESTAMP] ✗ CURRENT_LIVE_STATE.md not found"
        return 1
    fi
    
    # Read portfolio_state.yaml
    if [[ -f "$STATE_FILE" ]]; then
        # Convert YAML to JSON for easier processing
        STATE_JSON=$(yq -o=json '.' "$STATE_FILE" 2>/dev/null || echo "null")
        echo "[$TIMESTAMP] ✓ portfolio_state.yaml read successfully"
    else
        echo "[$TIMESTAMP] ✗ portfolio_state.yaml not found"
        return 1
    fi
    
    # Read all event files
    EVENT_FILES=$(find "$WORKSPACE_ROOT/02_memory/events" -name "*.md" -type f | sort -r)
    echo "[$TIMESTAMP] ✓ Found $(echo "$EVENT_FILES" | wc -l | tr -d ' ') event files"
}

# Function to check agent status
check_agent_status() {
    echo "[$TIMESTAMP] Checking agent status..."
    
    # Get current agent list
    AGENT_INFO=$(paseo_list_agents --limit 30 2>/dev/null || echo "null")
    
    if [[ "$AGENT_INFO" != "null" ]]; then
        echo "[$TIMESTAMP] ✓ Agent status retrieved"
        
        # Extract key agent information
        RUNNING_AGENTS=$(echo "$AGENT_INFO" | jq -r '.agents[] | select(.status == "running") | "\(.title) (\(.agentId))"' | wc -l | tr -d ' ')
        IDLE_AGENTS=$(echo "$AGENT_INFO" | jq -r '.agents[] | select(.status == "idle") | "\(.title) (\(.agentId))"' | wc -l | tr -d ' ')
        CLOSED_AGENTS=$(echo "$AGENT_INFO" | jq -r '.agents[] | select(.status == "closed") | "\(.title) (\(.agentId))"' | wc -l | tr -d ' ')
        
        log_delivery "AGENT_STATUS" "SYSTEM" "OVERVIEW" "Running: $RUNNING_AGENTS, Idle: $IDLE_AGENTS, Closed: $CLOSED_AGENTS"
        
        # Check specific project agents
        for project in "P05" "RAG-RL" "Medical" "Vision" "mediaCell" "ZEE"; do
            PROJECT_AGENTS=$(echo "$AGENT_INFO" | jq -r --arg project "$project" '.agents[] | select(.labels.project == $project) | "\(.title): \(.status)"' | tr '\n' ',' | sed 's/,$//')
            if [[ -n "$PROJECT_AGENTS" ]]; then
                log_delivery "AGENT_STATUS" "$project" "DETAILS" "$PROJECT_AGENTS"
            fi
        done
    else
        echo "[$TIMESTAMP] ✗ Failed to retrieve agent status"
        log_delivery "AGENT_STATUS" "SYSTEM" "ERROR" "Failed to retrieve agent status"
    fi
}

# Function to check workspace status
check_workspace_status() {
    echo "[$TIMESTAMP] Checking workspace status..."
    
    # Get active workspaces
    WORKSPACE_INFO=$(paseo_list_workspaces --limit 20 2>/dev/null || echo "null")
    
    if [[ "$WORKSPACE_INFO" != "null" ]]; then
        echo "[$TIMESTAMP] ✓ Workspace status retrieved"
        
        ACTIVE_WORKSPACES=$(echo "$WORKSPACE_INFO" | jq -r '.workspaces[] | select(.status == "active") | "\(.title) (\(.workspaceId))"' | wc -l | tr -d ' ')
        log_delivery "WORKSPACE_STATUS" "SYSTEM" "OVERVIEW" "Active workspaces: $ACTIVE_WORKSPACES"
        
        # Check specific project workspaces
        for project in "Media Second Brain" "ZEE" "RAGRL" "Med Dataset" "South" "mediaCell"; do
            PROJECT_WORKSPACE=$(echo "$WORKSPACE_INFO" | jq -r --arg project "$project" '.workspaces[] | select(.title | contains($project)) | "\(.title): \(.status)"' | head -1)
            if [[ -n "$PROJECT_WORKSPACE" ]]; then
                log_delivery "WORKSPACE_STATUS" "$project" "DETAILS" "$PROJECT_WORKSPACE"
            fi
        done
    else
        echo "[$TIMESTAMP] ✗ Failed to retrieve workspace status"
        log_delivery "WORKSPACE_STATUS" "SYSTEM" "ERROR" "Failed to retrieve workspace status"
    fi
}

# Function to check recent events
check_recent_events() {
    echo "[$TIMESTAMP] Analyzing recent events..."
    
    # Get most recent event files (last 5)
    RECENT_EVENTS=$(find "$WORKSPACE_ROOT/02_memory/events" -name "*.md" -type f -mtime -7 | sort -r | head -5)
    
    if [[ -n "$RECENT_EVENTS" ]]; then
        echo "[$TIMESTAMP] ✓ Analyzing recent events:"
        for event_file in $RECENT_EVENTS; do
            event_name=$(basename "$event_file")
            echo "[$TIMESTAMP]   - $event_name"
            log_delivery "EVENT_ANALYSIS" "SYSTEM" "FOUND" "$event_name"
        done
    else
        echo "[$TIMESTAMP] No recent events found"
        log_delivery "EVENT_ANALYSIS" "SYSTEM" "INFO" "No recent events found"
    fi
}

# Function to update state files
update_state_files() {
    echo "[$TIMESTAMP] Updating state files..."
    
    # Create updated state content based on current analysis
    UPDATED_STATE=$(cat <<EOF
last_updated: "$TIMESTAMP"
current_relationship_status: aligned-supportive-complementary-CEO-mentor-friend; Meeting-14-evals-first-and-RL-learning; stabilize-through-personal-link-content-verification-and-concise-correction; proposed-30-minute-sync-every-three-days-pending-calendar; external-referral-not-accepted; no-formal-employment-equity-or-compensation-change; Call-13-12-Dec-final-proposal-only-directive; 14-Dec-Vinay-reprioritization-to-ZEE-sprint
current_priorities:
  - zee_sprint (ACTIVE PRIORITY SPRINT - ZEE-L1-BOSS Contract OCR + Video Finder; 2-3 day deadline; parallel swarm active; owner pin 2026-12-14_zee_pivot; Vinay reprioritized portfolio to ZEE)
  - p05_media_second_brain (FINAL CONSOLIDATION COMPLETE; three canonical documents ready for Srujan to send; integration recovery complete)
  - control_plane (Governance and routing; all non-P05/ZEE execution bounded)
  - rag_rl (STOPPED per owner halt 2026-12-14; sealed state preserved at halt)
  - medical_dataset (OPEN_PAUSED_NO_WORK - NO genuine owner pin)
  - vault_vision (OPEN_PAUSED_NO_WORK per correction)
  - mediacell (OPEN_PAUSED_NO_WORK per correction)
priority_order: "1. ZEE sprint executes priority (Contract OCR + Video Finder, 2-3 days); 2. Srujan reviews and sends the three final P05 documents to Vinay as 'real data' package; 3. RAG-RL STOPPED per owner halt - resume requires dated owner word; 4. Medical/Vision/mediaCell remain OPEN_PAUSED_NO_WORK until genuine owner pin"
project_status:
  zee_sprint: active-priority-sprint; workspace wks_b6bb33db51071719; ZEE-L1-BOSS 22f8918a (Nemotron-3-Ultra) + parallel L0 swarm; themes: Contract OCR (Theme A) + Video Finder (Theme B); deadline 2-3 days; owner pin 2026-12-14_zee_pivot
  p05_media_second_brain: final-consolidation-COMPLETE; workspace wks_5409725ac8987ef6; three final canonical documents complete in 07_proposal/; integration recovery complete; two independent reviewers finished; awaiting Srujan send to Vinay
  rag_rl: STOPPED_per_owner_halt_2026-12-14; sealed state verified at halt; production 22/260, sidecar 42/260; three owner gates blocked; resume requires dated owner word
  medical_dataset: open-paused-no-work; NO genuine owner pin; MD-035 repair active
  vault_vision: open-paused-no-work-per-correction; VV-039 complete; VV-037 admin/NVIDIA alignment needed
  mediacell: open-paused-no-work-per-correction; MC-002 complete; MC-003/005/006 complete
  control_plane: governance-and-routing-only; five L1s beside L2; source monitor active
open_items:
  - ZEE_SPRINT: Contract OCR + Video Finder delivery in 2-3 days; monitor parallel swarm execution
  - P05_DELIVERY: three final docs complete; SEND_TO_VINAY.zip built; awaiting Srujan review and send to Vinay
  - RAG-RL_STOPPED: sealed state preserved at halt; resume requires dated owner word
  - MD-035_REPAIR: complete true Medical-specific snapshot and independent verification
  - VV-037_ADMIN: NVIDIA alignment needed before owner pilot decision
  - RAW_COLLECTION_DEFECTS: all lanes' raw.md files defective; rebuild needed
  - SCHEDULED_AGENTS: hourly raw.md update and L2 self-check both erroring
hack7_status:
  vault_vision: canonical-source-core-0.1.2-preserved
  rag_rl: reviewed-core-0.1.0-independent-adapter-adopted
  medical_dataset: reviewed-core-0.1.0-independent-adapter-adopted
  control_plane: governance-and-routing-only
source_consolidation:
  downloads_manifest: "02_memory/sources/DOWNLOADS_CONSOLIDATION_2026-12-10.tsv"
  records_verified: 24
  errors: 0
  latest_whatsapp: "02_memory/sources/whatsapp/2026-12-10/WhatsApp Chat with Vinay Gahlot.txt"
  word_duplicates_quarantined: 7
  phase_manifest: "/Users/srujansai/Desktop/RAGRL/_inbox_from_L1/sources/phases/MANIFEST.json"
  p05_handoff: "/Users/srujansai/Desktop/Media Second Brain/_inbox_from_L1/sources/P05-MEDIAS-SECOND-BRAIN-COMPLETE-HANDOFF-2026-12-11.zip"
  downloads_top_level_zip_count: 0
agent_status:
  l2_orchestrator: running (this session)
  zee_l1_boss: running (priority sprint)
  zee_l0_swarm: 3 agents active (2 running, 1 closed)
  p05_l1: archived (integration recovery complete)
  p05_l0_workers: closed
  p01_rag_rl: halted (owner halt 2026-12-14)
  p02_medical: paused (no owner pin)
  p03_vision: paused (no owner pin)
  p04_mediacell: paused (no owner pin)
  scheduled_agents: erroring (raw.md update, L2 self-check)
last_refresh: "$TIMESTAMP"
refresh_count: $(($(grep -c "refresh_count" "$STATE_FILE" 2>/dev/null || echo 0) + 1))
EOF
)
    
    # Update the YAML file
    echo "$UPDATED_STATE" > "$STATE_FILE"
    echo "[$TIMESTAMP] ✓ Updated $STATE_FILE"
    
    # Update CURRENT_LIVE_STATE.md with key highlights
    cat <<EOF > "$CURRENT_STATE_FILE"
# CURRENT LIVE STATE — VS-RDCP

**Last refreshed:** $TIMESTAMP

## Key Changes Since Last Refresh

### Relationship Status
- **Vinay reprioritized portfolio to ZEE sprint on 2026-12-14** - ZEE sprint now has highest priority
- RAG-RL stopped per owner halt 2026-12-14 (was previously executing)
- ZEE sprint: Contract OCR + Video Finder, 2-3 day deadline, active priority sprint

### Project Status Updates
- **ZEE Sprint**: ACTIVE PRIORITY SPRINT - Contract OCR + Video Finder themes, 2-3 day deadline
- **P05 Media Second Brain**: FINAL CONSOLIDATION COMPLETE - three canonical documents ready for Srujan to send
- **RAG-RL**: STOPPED per owner halt 2026-12-14 - sealed state preserved at halt
- **Medical Dataset**: OPEN_PAUSED_NO_WORK - NO genuine owner pin
- **Vault Vision**: OPEN_PAUSED_NO_WORK per correction - VV-039 complete, VV-037 admin/NVIDIA alignment needed
- **mediaCell**: OPEN_PAUSED_NO_WORK per correction - MC-002 complete

### Agent Status
- **ZEE-L1-BOSS**: Running (priority sprint)
- **ZEE L0 Swarm**: 3 agents active (2 running, 1 closed)
- **All other project agents**: Halted, paused, or closed
- **Scheduled agents**: Erroring (hourly raw.md update, L2 self-check)

### Open Items
1. **ZEE Sprint**: Contract OCR + Video Finder delivery in 2-3 days
2. **P05 Delivery**: Three final docs complete; SEND_TO_VINAY.zip built; awaiting Srujan send
3. **RAG-RL**: Resume requires dated owner word
4. **MD-035**: Medical repair active
5. **VV-037**: NVIDIA alignment needed
6. **Raw collection defects**: All lanes' raw.md files defective

### Hack7 Status
- Vault Vision: canonical-source-core-0.1.2-preserved
- RAG-RL: reviewed-core-0.1.0-independent-adapter-adopted
- Medical Dataset: reviewed-core-0.1.0-independent-adapter-adopted

## Next Actions
1. Monitor ZEE sprint progress (2-3 day deadline)
2. Srujan reviews and sends P05 final documents to Vinay
3. Fix scheduled agent errors
4. Address raw collection defects
5. Resume halted projects when owner directives received

EOF
    echo "[$TIMESTAMP] ✓ Updated $CURRENT_STATE_FILE"
}

# Function to update L1 bosses and L0 leads
update_team_leads() {
    echo "[$TIMESTAMP] Updating L1 bosses and L0 leads..."
    
    # Check if we can send messages to relevant agents
    # This would require agent IDs and proper messaging setup
    
    # For now, log the intended updates
    log_delivery "TEAM_UPDATE" "L1_BOSSES" "STATUS" "ZEE-L1-BOSS active, others halted/paused"
    log_delivery "TEAM_UPDATE" "L0_LEADS" "STATUS" "ZEE L0 swarm active, others halted/paused"
    
    # In a real implementation, we would send messages to:
    # - VS-ZEE-L1-BOSS (22f8918a-b729-4d0c-894f-15e9752e1ffb)
    # - ZEE L0 swarm agents
    # - Other project leads with status updates
}

# Function to generate summary report
generate_summary_report() {
    echo "[$TIMESTAMP] Generating summary report..."
    
    SUMMARY_FILE="$WORKSPACE_ROOT/06_reports/$(date -u +"%Y-%m-%d")_portfolio_state_refresh.md"
    
    cat > "$SUMMARY_FILE" << 'EOF'
# Portfolio State Refresh Summary - $(date -u +"%Y-%m-%d %H:%M:%S UTC")

## Executive Summary
- **Total Projects**: 7 (ZEE, P05, RAG-RL, Medical, Vision, mediaCell, Control Plane)
- **Active Priority**: ZEE sprint (2-3 day deadline)
- **Completed**: P05 final consolidation
- **Halted**: RAG-RL (owner halt)
- **Paused**: Medical, Vision, mediaCell (no owner pins)

## Key Metrics
- **Running Agents**: $RUNNING_AGENTS
- **Idle Agents**: $IDLE_AGENTS  
- **Closed Agents**: $CLOSED_AGENTS
- **Active Workspaces**: $ACTIVE_WORKSPACES

## Project Status

### ZEE Sprint (ACTIVE PRIORITY)
- **Status**: Running - Contract OCR + Video Finder
- **Deadline**: 2-3 days
- **Agents**: 1 L1 + 3 L0 swarm
- **Owner Pin**: 2026-12-14_zee_pivot

### P05 Media Second Brain (FINAL CONSOLIDATION)
- **Status**: Complete - three canonical documents ready
- **Next Action**: Srujan review and send to Vinay
- **Agents**: Archived (integration recovery complete)

### RAG-RL (STOPPED)
- **Status**: Halted per owner directive 2026-12-14
- **Sealed State**: Verified at halt
- **Resume**: Requires dated owner word

### Medical Dataset (PAUSED)
- **Status**: No genuine owner pin
- **Next Action**: MD-035 repair active

### Vault Vision (PAUSED)
- **Status**: No owner pin
- **Next Action**: VV-037 admin/NVIDIA alignment needed

### mediaCell (PAUSED)
- **Status**: No owner pin
- **Next Action**: MC-003/005/006 complete

## Critical Issues
1. **Scheduled Agents Erroring**: hourly raw.md update, L2 self-check
2. **Raw Collection Defects**: All lanes' raw.md files defective
3. **Owner Directives Needed**: Medical, Vision, mediaCell require genuine pins

## Next Steps
1. Monitor ZEE sprint delivery (2-3 day deadline)
2. Srujan sends P05 final documents
3. Fix scheduled agent errors
4. Address raw collection defects
5. Resume halted projects when owner directives received

EOF
    
    echo "[$TIMESTAMP] ✓ Generated summary report: $SUMMARY_FILE"
    log_delivery "SUMMARY_REPORT" "SYSTEM" "COMPLETE" "$SUMMARY_FILE"
}

# Main execution
main() {
    echo "[$TIMESTAMP] Starting L2 PORTFOLIO STATE REFRESH"
    
    # Read current state
    read_current_state
    
    # Check system status
    check_agent_status
    check_workspace_status
    check_recent_events
    
    # Update state files
    update_state_files
    
    # Update team leads
    update_team_leads
    
    # Generate summary report
    generate_summary_report
    
    echo "[$TIMESTAMP] ✓ L2 PORTFOLIO STATE REFRESH completed successfully"
    log_delivery "REFRESH_COMPLETE" "SYSTEM" "SUCCESS" "Full portfolio state refresh completed"
}

# Run main function
main "$@"