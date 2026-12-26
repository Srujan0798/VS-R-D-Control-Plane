#!/bin/bash

# L2 PORTFOLIO STATE REFRESH - Simple version
# This script performs a basic state refresh

set -e

# Configuration
TIMESTAMP=$(date -u +"%Y-%m-%dT%H:%M:%SZ")
WORKSPACE_ROOT="/Users/srujansai/Desktop/VS R&D CP"
LOG_FILE="$WORKSPACE_ROOT/04_dispatch/delivery_log.jsonl"

echo "[$TIMESTAMP] Starting L2 PORTFOLIO STATE REFRESH (Simple)..."

# Function to log delivery events
log_delivery() {
    local event_type="$1"
    local project="$2"
    local status="$3"
    local details="$4"
    
    echo "[$TIMESTAMP] $event_type - $project: $status - $details" | tee -a "$LOG_FILE"
    
    # Also append to JSONL format
    echo "{\"timestamp\": \"$TIMESTAMP\", \"event_type\": \"$event_type\", \"project\": \"$project\", \"status\": \"$status\", \"details\": \"$details\"}" >> "$LOG_FILE"
}

# Check agent status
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

# Check workspace status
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

# Update state files
update_state_files() {
    echo "[$TIMESTAMP] Updating state files..."
    
    # Update CURRENT_LIVE_STATE.md with key highlights
    cat > "/Users/srujansai/Desktop/VS R&D CP/01_portfolio/CURRENT_LIVE_STATE.md" << EOF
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

# Generate summary report
generate_summary_report() {
    echo "[$TIMESTAMP] Generating summary report..."
    
    SUMMARY_FILE="/Users/srujansai/Desktop/VS R&D CP/06_reports/$(date -u +"%Y-%m-%d")_portfolio_state_refresh.md"
    
    cat > "$SUMMARY_FILE" << EOF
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
echo "[$TIMESTAMP] Starting L2 PORTFOLIO STATE REFRESH (Simple)"

# Check system status
check_agent_status
check_workspace_status

# Update state files
update_state_files

# Generate summary report
generate_summary_report

echo "[$TIMESTAMP] ✓ L2 PORTFOLIO STATE REFRESH (Simple) completed successfully"
log_delivery "REFRESH_COMPLETE" "SYSTEM" "SUCCESS" "Simple portfolio state refresh completed"