---
name: pi-af-sdk-elements
description: Expert reference for the PI AF SDK object model (AFDatabase, AFElement, AFAttribute, AFElementTemplate) and when to use it instead of the older PI SDK, from the official AF SDK documentation. Use when a question concerns how elements are found, loaded, or queried through the AF SDK, or why an AF SDK call returns less data than expected.
---

# AF SDK elements and object model

## Concepts

- The AF SDK organizes data as an asset model. Users model physical objects, such as reactors, transformers, and meters, as elements.
- An element holds attributes. An attribute can reference PI System data, design data, or data from other systems.
- The AF SDK data access methods in the `OSIsoft.AF.Data` and `OSIsoft.AF.PI` namespaces replace the older PI SDK for most work. The official docs say AF SDK is almost always the better choice.
- Element and attribute objects are created from templates. `FindElementsByTemplate` returns the elements instantiated from one `AFElementTemplate`.

Sources:
- https://docs.aveva.com/bundle/af-sdk/page/html/af-sdk-overview.htm
- https://docs.aveva.com/bundle/af-sdk/page/html/Methods_T_OSIsoft_AF_Asset_AFElement.htm

## Reading attribute values

- `AFAttribute.GetValue` gets a value from the data reference. Overloads take an `AFTimeRange`, an `AFTime`, or an `AFCase`, and an optional units-of-measure argument.
- `AFAttribute.GetValues` returns a collection of `AFValue` for a time range. Use it for a series rather than a single value.
- `AFAttributes.GetValue` does the same for a list of attributes in one call.

Sources:
- https://docs.aveva.com/bundle/af-sdk/page/html/Methods_T_OSIsoft_AF_Asset_AFAttribute.htm
- https://docs.aveva.com/bundle/af-sdk/page/html/Methods_T_OSIsoft_AF_Asset_AFAttributes.htm

## Loading and querying

- `LoadAttributes` partially loads a list of elements with the attributes you name. Use it to avoid loading every attribute when you only need a few.
- `GetAttributeByTrait` and `GetAttributesByTrait` find child attributes by trait. Use them when attribute names vary between templates.
- `GetParents` returns elements that reference this element through a given reference type. Use it to walk up a hierarchy.
- Paged methods return partial results. Check the paging parameters before assuming a result is complete.

## Expert checks

- If an element looks incomplete, check whether its attributes were loaded. A partially loaded element can look like it has no attributes.
- Use `ApplyQueryDate` when you need values as of a specific time. Without it, the object is in the current context.
- Changes made through the SDK need `ApplyChanges` to reach other users. A read-only query does not need it.
- This MCP server does not run the AF SDK. It calls the PI Web API. Some SDK behaviour, such as partial loading, is not visible through it.
