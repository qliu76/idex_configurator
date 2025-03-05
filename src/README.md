# Truckee Demo
## Project Overview
> NOTE: This project is to support demo unit from Truckee Automated Aseptic
sampling technology.  More functions, such as titer measurment (peak calculation)
can be added later.

The Truckee project applies innovative way to use film degasser (9000-2071M) under
two different mode: under vacuum to pull/prime sample and degas sample, and under
pressurized air to push sample back to bioreactor.  It also acts as an aseptic barrier
when the air is pushing back through degassing film.​  It uses IDEX fluidic 
expertise to develop an sampling instrument to aseptically sample from a bioreactor and
could potentially perform extra analysis at line.

## Software/Firmware specification
The intent of this software is to enable a workflow of prime a sample line, additional
sample processes (such as collecting sample, LC analysis of an aliquot of sample, etc.)
and clear a sample line.  it also adds the freedom for user to define own method through
method development.

## Dependencies
### Users
The Truckee demo prototypes are controlled via a Single Board Computer (SBC). 
The software will be compiled into an exe and can be opened directly in Windows
environment.

### Development
Development of the software was under Windows. Python
3.10 was used for development (>= 3.10.2). Package dependencies are outlined
in requirements.txt:

```
# requirements.txt
numpy>=1.26.4
pandas>=2.2.2
pyinstaller>=6.7.0
pyserial>=3.5
PySide6>=6.7.1
schedule>=1.2.2
matplotlib
```

A special copy of the IDEX Python library, `C:/Users/qliu/Desktop/Python/idex_configurator/ihslibrary-0.6-py3-none-any.whl` (version 1.0.1), is also
required. This copy is based on old version of IDEX Python Library, with addtional
module support, such as SVM trigger support, degasser module support.

## Required Hardware
The following list of hardware is required to successfully operate the
software:

| Type | Manufacturer | Model | Communication | Qty
| --- | --- | --- | --- | --- |
| Sampling Pump (2500 uL) | IDEX | VFP-2500NPCS-40C2XXA-0085 | I2C | 1 |
| Film Degasser Chamber | IDEX | 9000-2071 | --- | 6 |
| Degasser Pump | IDEX | 9000-1921 | I2C | 2 |
| Valve 1/3/5 (12/13) | IDEX | PR090723A | I2C | 1 |
| PS200 Pressure Sensor | IDEX | I2C PS200F 1 PACK | I2C | 1 |
| SIB Board | IDEX | 4802002 | UART | 1 |
| HTRS Board | IDEX | 8382121 | I2C | 2 |
| Pinch Valve | Lee Company | LXRA2405000B | Logic | 4 |
| Pinch Valve | Clippard | NPV2-1C-03-24 | Logic | 4 |
| Bubble Sensor | Panasonic |  BE-A301P - (5 Volt) | Analog | 1 |
| SVM Board | IDEX | 4562101 | I2C | 1 |
| Optical assembly | IDEX | PR031324A | Analog | 1 |

## Software Flowcharts
### Application Flow 
```mermaid
flowchart TB
    Exe[Start exe] --> TahoeGui
    subgraph TahoeGui[TahoeGUI.py]
        direction LR

        subgraph Messenger[services/messenger.py]
            direction TB
            MessengerInit["Initialize messenger service"]
        end
        
        subgraph Core[core.py]
            direction TB
            CoreInit["Initialize Tahoe core services"]
        end

        subgraph RunApp["TahoeGUI.run_app()"]
            direction TB
            NotificationThread["Start message notification thread"]
            MainThread["Start main GUI loop"]

            NotificationThread --> MainThread
        end

        Messenger --> Core
        Core --> RunApp
    end

    subgraph MainLoop["TahoeGUI.run_ui_loop()"]
        direction TB
        EventCheck[Check for UI event]
        IsEvent{Was event received?}
        Event[Run workflow for received event]
        Timeout[Timeout: Update button states and pressure indicators]

        EventCheck --> IsEvent
        IsEvent -- Yes --> Event
        IsEvent -- No --> Timeout
        Event --> EventCheck
        Timeout --> EventCheck
    end

        
    TahoeGui --> MainLoop
    MainLoop --> Close[Prompt user if they want to exit application]
    Close -- Yes --> Shutdown[Close serial connections]
    Close -- No --> MainLoop
    Shutdown --> Exit[Application exits]
```

### UV detector test
A sequence for running sample through the proA column and saving UV data.
Sample is sent to waste and not passed onwards to the W valve.

```mermaid
flowchart TB
    Start[UV detector test started]
    InitializePumps[Ensure pumps are homed and fully dispensed]
    SaveData[Save UV data to file]

    subgraph CleanColumn["Rinse column path, column, and sample loop"]
        direction TB
        CleanElution["Load pump 1 with elution buffer (port 11),</br> and dispense to column (port 10)"]
        CleanBinding["Load pump 1 with binding buffer (port 12),</br> and dispense to column (port 10)"]

        CleanElution --> CleanBinding
    end

    subgraph ProA["ProA trap and elute"]
        direction TB
        Valve2[Change valve 2 to position 1]
        ColumnLoadInit["Load pump 1 with binding buffer (port 12),</br> and sample (port 4)"]
        ColumnLoad["Load sample onto column (port 10)"]
        RecordLoad[Record time, UV, and pressure data during sample loading]
        ColumnLoadRinse["Load pump 1 with binding buffer (port 12),</br> and dispense to column (port 10)"]
        ElutionInit["Load pump 1 with working fluid (port 12), and elution buffer (port 11)"]
        Elution["Begin elution of sample off column (port 10)"]
        Record[Record time, UV, and pressure data during elution]
        ElutionFinish["Dispense remaining elution buffer through column (port 10)"]

        Valve2 --> ColumnLoadInit
        ColumnLoadInit --> ColumnLoad
        ColumnLoad --> RecordLoad
        RecordLoad --> ColumnLoadRinse
        ColumnLoadRinse --> ElutionInit
        ElutionInit --> Elution
        Elution --> Record
        Record --> TrapSample
        TrapSample --> ElutionFinish
    end

    Start --> InitializePumps
    InitializePumps --> CleanColumn
    CleanColumn --> ProA
    ProA --> SaveData
```

### System Initialization workflows
```mermaid
flowchart TB
    
```

### Dilution
```mermaid
flowchart TB
    Start[Dilution workflow started]
    DilutionPopup[Send popup event to main loop]
    UserInput[User inputs dilution factor into popup]
    DilutionFactor[Calculate flow rates and volumes for dilution factor]
    InitializePumps[Ensure pumps are homed and fully dispensed]
    SetOutputValves[Set valve 6 and output valve to correct positions for target sample loop]
    CleanOutput["Flush line to output valve (port 7) with binding buffer (port 12)"]
    DilutionInit["Load pump 1 with working fluid (port 12),</br> air (port 3), and sample (port 4)"]
    DilutionPrime["Dispense pumps 1 (port 7) and 3 to prime lines to mixing tee"]
    Dilution[Run pumps 1 and 3 at target flow rates for dilution]
    WaitRecord[Wait for dilution and record pressure]
    EventOutTrue[Set Tahoe event out 1 to True]
    WaitLC["Wait for LC to trigger MX valve (position depends on loop being used)"]
    EventOutFalse[Set Tahoe event out 1 to False]
    Cleanup["Finish dispensing pumps 1 (port 7) and 3 to waste"]

    Start --> DilutionPopup
    DilutionPopup --> UserInput
    UserInput --> DilutionFactor
    DilutionFactor --> InitializePumps
    InitializePumps --> SetOutputValves
    SetOutputValves --> CleanOutput
    CleanOutput --> DilutionInit
    DilutionInit --> DilutionPrime
    DilutionPrime --> Dilution
    Dilution --> WaitRecord
    WaitRecord --> EventOutTrue
    EventOutTrue --> WaitLC
    WaitLC --> EventOutFalse
    EventOutFalse --> Cleanup
```


### Trypsin
Trypsin workflow is still in development, the below flowchart outlines the
current implementation and will be updated as progress is made.

```mermaid
flowchart TB
    Start[Trypsin workflow started]
    InitializePumps[Ensure pumps are homed and fully dispensed]
    SaveData[Save UV data to file]
    SetTemp1[Set reaction coil to 90C]

    subgraph CleanColumn["Rinse column path, column, and sample loop"]
        direction TB
        CleanElution["Load pump 1 with elution buffer (port 11),</br> and dispense to column (port 10)"]
        CleanBinding["Load pump 1 with binding buffer (port 12),</br> and dispense to column (port 10)"]

        CleanElution --> CleanBinding
    end

    subgraph ProA["ProA trap and elute"]
        direction TB
        Valve2[Change valve 2 to position 1]
        ColumnLoadInit["Load pump 1 with binding buffer (port 12),</br> and sample (port 4)"]
        ColumnLoad["Load sample onto column (port 10)"]
        ColumnLoadRinse["Load pump 1 with binding buffer (port 12),</br> and dispense to column (port 10)"]
        ElutionInit["Load pump 1 with working fluid (port 12), and elution buffer (port 11)"]
        Elution["Begin elution of sample off column (port 10)"]
        Record[Record time, UV, and pressure data during elution]
        TrapSample["Change valve 2 to position 2 <br>(at target pump counts)"]
        ElutionFinish["Dispense remaining elution buffer through column (port 10)"]

        Valve2 --> ColumnLoadInit
        ColumnLoadInit --> ColumnLoad
        ColumnLoad --> ColumnLoadRinse
        ColumnLoadRinse --> ElutionInit
        ElutionInit --> Elution
        Elution --> Record
        Record --> TrapSample
        TrapSample --> ElutionFinish
    end

    subgraph PrimeSample["Pre-denature steps"]
        direction TB
        PumpInit["Load pump 2 with working fluid (V3: port 1)"]
        PrimeInit["Aspirate volume of line from valve 2 to 5, and volume </br> from valve 5 to valve 3 minus 20 uL into pump 2 </br> (V3: port 2, V5: port 7)"]
        AirWaste["Dispense excess air to waste (V3: port 5)"]
        Sample1["Aspirate sample until half has crossed valve 5 (V3: port 2, V5: port 7)"]
        Neutralize["Aspirate neutralizing buffer (V5: port 8) and denaturant (V5: port 9)"]
        PrimeInit2["Aspirate rest of sample loop volume (V5: port 7)"]
        Degass1["Send sample segment to degasser (V5: port 4) for 2 min and then pull back"]
        Mixing1["Perform in-line mixing of combined sample segment (V5: port 5)"]

        PumpInit --> PrimeInit
        PrimeInit --> AirWaste
        AirWaste --> Sample1
        Sample1 --> Neutralize
        Neutralize --> PrimeInit2
        PrimeInit2 --> Degass1
        Degass1 --> Mixing1
    end

    subgraph Denature["Denature steps"]
        direction TB
        TempCheck1[Confirm that reaction coil is at 90C]
        PinchValveWaste1[Open reaction coil pinch valve to waste]
        SendSample1["Send sample segment to reaction coil (V3: port 2, V5: port 6)"]
        PinchValveAir1["Open reaction coil pinch valve to air and set valve 5 </br> to mixing coil (V5: port 5) to prevent sample expansion"]
        Incubate1[Incubate for 30 min at 90C]
        Cooldown1[Set reaction coil to 30C and wait 2 min to cool down sample]
        Reset1["Replace working fluid (V3: port 1) and air (V3: port 3) to avoid air segment breakdown"]
        PullSample1["Pull sample from reaction coil (V5: port 6)"]
        SetTemp2[Set reaction coil to 60C and open pinch valve to waste]
        Degass2["Send sample segment to degasser (V5: port 4) for 4 min and then pull back"]

        TempCheck1 --> PinchValveWaste1
        PinchValveWaste1 --> SendSample1
        SendSample1 --> PinchValveAir1
        PinchValveAir1 --> Incubate1
        Incubate1 --> Cooldown1
        Cooldown1 --> Reset1
        Reset1 --> PullSample1
        PullSample1 --> SetTemp2
        SetTemp2 --> Degass2
    end

    subgraph Reduction["Reduction steps"]
        direction TB
        Reduce1["Aspirate reducing agent (V3: port 7)"]
        Degass3["Send sample segment to degasser (V3: port 2, V5: port 4) for 2 min and then pull back"]
        Mixing2["Perform in-line mixing of combined sample segment (V5: port 5)"]
        TempCheck2[Confirm that reaction coil is at 60C]
        PinchValveWaste2[Open reaction coil pinch valve to waste]
        SendSample2["Send sample segment to reaction coil (V3: port 2, V5: port 6)"]
        PinchValveAir2["Open reaction coil pinch valve to air and set valve 5 </br> to mixing coil (V5: port 5) to prevent sample expansion"]
        Incubate2[Incubate for 30 min at 60C]
        Cooldown2[Set reaction coil to 30C and wait 2 min to cool down sample]
        Reset2["Replace working fluid (V3: port 1) and air (V3: port 3) to avoid air segment breakdown"]
        PullSample2["Pull sample from reaction coil (V5: port 6)"]
        SetTemp3[Set reaction coil to 37C and open pinch valve to waste]
        Degass4["Send sample segment to degasser (V5: port 4) for 2 min and then pull back"]

        Reduce1 --> Degass3
        Degass3 --> Mixing2
        Mixing2 --> TempCheck2
        TempCheck2 --> PinchValveWaste2
        PinchValveWaste2 --> SendSample2
        SendSample2 --> PinchValveAir2
        PinchValveAir2 --> Incubate2
        Incubate2 --> Cooldown2
        Cooldown2 --> Reset2
        Reset2 --> PullSample2
        PullSample2 --> SetTemp3
        SetTemp3 --> Degass4
    end

    subgraph Alkylation["Alkylation steps"]
        direction TB
        Alkylate["Aspirate alkylation agent (V3: port 8)"]
        Degass5["Send sample segment to degasser (V3: port 2, V5: port 4) for 2 min and then pull back"]
        Mixing3["Perform in-line mixing of combined sample segment (V5: port 5)"]
        SendSample3["Send sample segment to mixing coil (V3: port 2, V5: port 5)"]
        Incubate3[Incubate for 20 min at room temp]
        PullSample3["Pull sample from mixing coil (V5: port 5)"]
        Reduce2["Aspirate reducing agent (V3: port 7)"]
        Degass6["Send sample segment to degasser (V3: port 2, V5: port 4) for 2 min and then pull back"]
        Mixing4["Perform in-line mixing of combined sample segment (V5: port 5)"]

        Alkylate --> Degass5
        Degass5 --> Mixing3
        Mixing3 --> SendSample3
        SendSample3 --> Incubate3
        Incubate3 --> PullSample3
        PullSample3 --> Reduce2
        Reduce2 --> Degass6
        Degass6 --> Mixing4
    end

    subgraph Desalt["Desalting steps"]
        direction TB
        Valve4Load["Set valve 4 to loading position (V4: port 1)"]
        Degass7["Send sample segment to degasser (V3: port 2, V5: port 4) for storage"]
        Waste1["Send remaining pump volume to waste (V3: port 5)"]
        DesaltInit1["Load new working fluid (V3: port 1), air (V3: port 3), dilution buffer (V3: port 12), and a second air segment (V3: port 3)"]
        Waste2["Flush line between valves 3 and 5 to waste (V3: port 2, V5: port 12) with leading air."]
        PullSample4["Pull sample from degasser (V5: port 4)"]
        DesaltSample["Run sample through desalt column (V3: port 11)"]
        Valve4Trap["Set valve 4 to inject position (V4: port 2) to trap sample"]
        DesaltRinse["Dispense remaining digestion buffer onto column, grab additional digestion buffer (V3: port 12) and rinse column"]
        Waste3["Send remaining pump volume to waste (V3: port 5)"]
        DesaltInit2["Load pump 2 with working fluid (V3: port 1)"]
        DesaltInit3["Aspirate volume of line from valve 3 to 4 minus 20 uL into pump 2 (V3: port 10)"]
        PullSample5["Pull sample from sample loop (V3: port 10)"]
        Degass8["Send sample segment to degasser (V3: port 2, V5: port 4) for 2 min and then pull back"]

        Valve4Load --> Degass7
        Degass7 --> Waste1
        Waste1 --> DesaltInit1
        DesaltInit1 --> Waste2
        Waste2 --> PullSample4
        PullSample4 --> DesaltSample
        DesaltSample --> Valve4Trap
        Valve4Trap --> DesaltRinse
        DesaltRinse --> Waste3
        Waste3 --> DesaltInit2
        DesaltInit2 --> DesaltInit3
        DesaltInit3 --> PullSample5
        PullSample5 --> Degass8
    end

    subgraph Trypsin["Trypsin digest steps"]
        direction TB
        Enzyme["Aspirate trypsin enzyme (V3: port 9)"]
        Degass9["Send sample segment to degasser (V3: port 2, V5: port 4) for 2 min and then pull back"]
        Mixing5["Perform in-line mixing of combined sample segment (V5: port 5)"]
        TempCheck3[Confirm that reaction coil is at 37C]
        PinchValveWaste3[Open reaction coil pinch valve to waste]
        SendSample4["Send sample segment to reaction coil (V3: port 2, V5: port 6)"]
        PinchValveAir3["Open reaction coil pinch valve to air and set valve 5 </br> to mixing coil (V5: port 5) to prevent sample expansion"]
        Incubate4[Incubate for 30 min at 60C]
        Cooldown3[Set reaction coil to 30C and wait 2 min to cool down sample]
        Reset2["Replace working fluid (V3: port 1) and air (V3: port 3) to avoid air segment breakdown"]
        PullSample6["Pull sample from reaction coil (V5: port 6)"]
        Degass10["Send sample segment to degasser (V5: port 4) for 2 min and then pull back"]

        Enzyme --> Degass9
        Degass9 --> Mixing5
        Mixing5 --> TempCheck3
        TempCheck3 --> PinchValveWaste3
        PinchValveWaste3 --> SendSample4
        SendSample4 --> PinchValveAir3
        PinchValveAir3 --> Incubate4
        Incubate4 --> Cooldown3
        Cooldown3 --> Reset3
        Reset3 --> PullSample6
        PullSample6 --> Degass10
    end

    subgraph Quench["Quenching steps"]
        direction TB
        SendSample5["Send half of sample segment to degasser (V3: port 2, V5: port 4)"]
        QuenchBuffer["Aspirate quench buffer (V3: port 2, V5: port 3)"]
        Degass11["Send sample segment to degasser (V3: port 2, V5: port 4) for 2 min and then pull back"]
        Mixing6["Perform in-line mixing of combined sample segment (V5: port 5)"]
        
        SendSample5 --> QuenchBuffer
        QuenchBuffer --> Degass11
        Degass11 --> Mixing6
    end


    subgraph Output["Load W valve with sample and trigger LCMS"]
        direction TB
        SetOutputValves[Set valve 6 and output valve to correct positions for target sample loop]
        SamplePush["Dispense pump 2 to output selector (V3: port 2, V5: port 1)"]
        EventOutTrue[Set Tahoe event out 1 to True]
        WaitLC[Wait for LC to trigger MX valve to position 2]
        EventOutFalse[Set Tahoe event out 1 to False]

        SetOutputValves --> SamplePush
        SamplePush --> EventOutTrue
        EventOutTrue --> WaitLC
        WaitLC --> EventOutFalse
    end

    Start --> InitializePumps
    InitializePumps --> CleanColumn
    CleanColumn --> ProA
    ProA --> SaveData
    SaveData --> SetTemp1
    SetTemp1 --> PrimeSample
    PrimeSample --> Denature
    Denature --> Reduction
    Reduction --> Alkylation
    Alkylation --> Desalt
    Desalt --> Trypsin
    Trypsin --> Quench
    Quench --> Output
```


### Bypass
```mermaid
flowchart TB
    Start[Bypass workflow started]
    InitializePumps[Ensure pumps are homed and fully dispensed]
    WValve[Set W valve to position 1]
    EventOutTrue[Set Tahoe event out 1 to True]
    WaitLC[Wait for LC to trigger MX valve to position 2]
    EventOutFalse[Set Tahoe event out 1 to False]

    subgraph LoadBypass["Load bypass loop"]
        direction TB
        BypassInit["Load pump 1 with working fluid (port 12),</br> air segment (port 3), and sample (port 4)"]
        BypassLoad["Dispense pump 1 to load bypass sample loop (port 9)"]
        BypassWaste["Switch valve 2 to capture sample,</br> dispense pump 1 to waste (port 9)"]

        BypassInit --> BypassLoad
        BypassLoad --> BypassWaste
    end

    subgraph PrimeSample["Prime sample line to valve 3"]
        direction TB
        PrimeInit["Aspirate volume of line from valve 2 to 3,</br> and half of sample loop into pump 2 (port 2)"]
        Neutralize["Aspirate neutralizing buffer (port 5)"]
        PrimeInit2["Aspirate rest of sample loop volume (port 2)"]
        Mixing["Perform in-line mixing of combined sample segment (port 23)"]
        PrimeLine["Dispense mixed sample back towards valve 2 (port 2)"]
        PrimeCleanup["Send excess to waste (port 1)"]

        PrimeInit --> Neutralize
        Neutralize --> PrimeInit2
        PrimeInit2 --> Mixing
        Mixing --> PrimeLine
        PrimeLine --> PrimeCleanup
    end

    subgraph DigestBypass["Load W valve with sample"]
        direction TB
        SampleLoad["Load pump 2 with working fluid (port 6),</br> air segment (port 12), and sample (port 2)"]
        SamplePush["Dispense pump 2 to load WValve sample loop (port 19)"]

        SampleLoad --> SamplePush
    end
    
    subgraph DigestCleanup["Cleanup steps for digest valve, valve 3"]
        direction TB
        SampleWaste["Dispense excess sample to waste (port 19)"]
        SampleLinePull["Aspirate remaining sample from sample</br> line and backfill with air (port 2)"]
        SampleLinePush["Dispense remaining sample and air to waste (port 1)"]
        AirPull["Aspirate air to fill transfer line (port 12)"]
        CleanWValve["Flush W valve sample loop with air (port 19)"]
        AirPull2["Aspirate air to fill transfer line (port 12)"]
        CleanMixingCoil["Flush mixing coil with air (port 19)"]
    
        SampleWaste --> SampleLinePull
        SampleLinePull --> SampleLinePush
        SampleLinePush --> AirPull
        AirPull --> CleanWValve
        CleanWValve --> AirPull2
        AirPull2 --> CleanMixingCoil
    end

    subgraph BypassCleanup["Cleanup steps for sample valve, valve 1"]
        direction TB
        AirPull3["Aspirate air to fill transfer line (port 3)"]
        CleanBypass["Flush bypass sample loop with air (port 9)"]
    
        AirPull3 --> CleanBypass
    end

    Start --> InitializePumps
    InitializePumps --> LoadBypass
    LoadBypass --> PrimeSample
    PrimeSample --> WValve
    WValve --> DigestBypass
    DigestBypass --> EventOutTrue
    EventOutTrue --> WaitLC
    WaitLC --> EventOutFalse
    EventOutFalse --> DigestCleanup
    DigestCleanup --> BypassCleanup
```
