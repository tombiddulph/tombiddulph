[![Tom Biddulph, .NET engineer in Leeds, UK. Open my interactive terminal portfolio.](terminal.svg?v=2)](https://terminal.tommyb.dev)

I build distributed systems in .NET. I like being able to reproduce a messaging bug on my laptop and follow a request across queues and workers in production.

That first problem led me to write an Azure Service Bus emulator. Then I wrote a second one in [Blood](https://blood-lang.org/) to see how small I could make it.

[**Open my terminal portfolio ↗**](https://terminal.tommyb.dev) and try `projects` or `help`.

## Selected projects

| Project | What you can do with it |
| --- | --- |
| **[Service Bus Lite](https://github.com/tombiddulph/servicebus-lite)** | Test with the official Azure Service Bus SDKs locally, inspect dead letters in Blazor and persist messages in SQLite. No Azure subscription or SQL Server required. |
| **[ServiceBlood](https://github.com/tombiddulph/serviceblood)** | Run a second implementation of the broker in a 1.28 MB native binary. |
| **[Linked Traces for Grafana](https://github.com/tombiddulph/grafana-linked-traces)** | See where time goes between asynchronous workers on one timeline. This prototype uses existing OpenTelemetry span links. |
| **[BlazorTerm](https://github.com/tombiddulph/BlazorTerm)** | Explore my portfolio through a shell, pipe commands together and inspect the traces they generate. |
| **[Reference Switcher](https://github.com/tombiddulph/ReferenceSwitcher)** | Swap a NuGet package for a local project in Rider, debug it and restore the original reference. |
| **[Azure Functions Test Host](https://github.com/tombiddulph/azure-functions-dotnet-worker-test-host)** | Run integration tests against isolated .NET Functions without deploying to Azure. |

## Open source contributions

- **[OpenTelemetry Collector](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/49399)** — Made HTTP success mapping configurable in the Azure Monitor exporter so expected responses such as a 404 on a cache miss can count as successful.
- **OpenTelemetry .NET** — [Added support for `/` in metric instrument names](https://github.com/open-telemetry/opentelemetry-dotnet/pull/4882) and [switched CI to the SDK’s built-in formatter](https://github.com/open-telemetry/opentelemetry-dotnet/pull/4881).
- **[SemanticBlazor](https://github.com/strakamichal/SemanticBlazor/pull/19)** — Built a reusable Semantic UI header component for Blazor.

<details>
<summary>View all merged upstream pull requests</summary>

<!-- upstream:start -->
- 2026-08-16 · [open-telemetry/opentelemetry-collector-contrib#49399](https://github.com/open-telemetry/opentelemetry-collector-contrib/pull/49399) — \[exporter/azuremonitor\] add configurable HTTP success mapping
- 2024-08-05 · [strakamichal/SemanticBlazor#19](https://github.com/strakamichal/SemanticBlazor/pull/19) — Add header component
- 2023-11-01 · [open-telemetry/opentelemetry-dotnet#4881](https://github.com/open-telemetry/opentelemetry-dotnet/pull/4881) — \[repo\] Update dotnet format ci job
- 2023-09-26 · [open-telemetry/opentelemetry-dotnet#4882](https://github.com/open-telemetry/opentelemetry-dotnet/pull/4882) — \[sdk\] Allow \`/\` in metric instrument names
- 2021-12-03 · [cleavera/canola#37](https://github.com/cleavera/canola/pull/37) — Updated seed values feature
<!-- upstream:end -->

</details>

### Feature proposals

- **[Pulumi Azure Native](https://github.com/pulumi/pulumi-azure-native/issues/4801)** — Requested a Service Bus API update to expose queue `userMetadata`.
- **[Grafana](https://github.com/grafana/grafana/issues/138845)** — Proposed showing linked OpenTelemetry traces on one waterfall in Explore.

## After hours

I'm experimenting with Native AOT and running a radio station on my Kubernetes homelab. Away from the keyboard, you'll usually find me cycling around Yorkshire, running or lifting weights.
