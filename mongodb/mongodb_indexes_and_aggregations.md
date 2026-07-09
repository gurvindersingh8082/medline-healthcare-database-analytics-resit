# MongoDB Indexes and Aggregations

## Indexes

```javascript
db.patient_service_cases.createIndex({ case_id: 1 }, { unique: true, name: "idx_case_id_unique" })
db.patient_service_cases.createIndex({ patient_id: 1 }, { name: "idx_patient_id" })
db.patient_service_cases.createIndex({ case_status: 1, priority: 1 }, { name: "idx_status_priority" })
db.patient_service_cases.createIndex({ opened_date: 1 }, { name: "idx_opened_date" })
db.patient_service_cases.createIndex({ "events.event_type": 1 }, { name: "idx_event_type" })
```

## Explain-plan query

Run before and after creating `idx_status_priority` and record
`totalDocsExamined`, `totalKeysExamined`, and `executionTimeMillis`.

```javascript
db.patient_service_cases.find(
  { case_status: "Open", priority: "High" },
  { _id: 0, case_id: 1, patient_id: 1, case_type: 1, priority: 1, case_status: 1 }
).explain("executionStats")
```

## Case-type aggregation

```javascript
db.patient_service_cases.aggregate([
  {$group: {
    _id: "$case_type",
    cases: {$sum: 1},
    open_or_escalated: {$sum: {$cond: [{$in: ["$case_status", ["Open", "Escalated"]]}, 1, 0]}},
    high_priority: {$sum: {$cond: [{$eq: ["$priority", "High"]}, 1, 0]}},
    avg_satisfaction: {$avg: "$satisfaction_after_case"}
  }},
  {$sort: {cases: -1}}
])
```

## Nested event aggregation

```javascript
db.patient_service_cases.aggregate([
  {$unwind: "$events"},
  {$group: {_id: "$events.event_type", events: {$sum: 1}, cases: {$addToSet: "$case_id"}}},
  {$project: {_id: 0, event_type: "$_id", events: 1, cases: {$size: "$cases"}}},
  {$sort: {events: -1}}
])
```
