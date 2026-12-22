"""
Migrate slave_camp_main.fomap so that it has declaration of `Hex = <X Value> <Y Value>` instead of HexX = ... and HexY = ...
"""
from pathlib import Path

# read file line by line. If we encounter HexX then save it in variable. 
# If we encounter HexY then save its value too. 
# If we encounter other line and inside block then record it to array
def convert_file(source:Path, destination: Path):
    nowInsideBlock=False;
    searchHeader = "[$Name";
    HexXName = "HexX";
    HexYName = "HexY";
    HexName = "Hex"
    currentHexX = "";
    currentHexY = "";
    currentBlockLines = [];
    lineNum = 0;
    with (source.open("r", encoding="utf-8", newline="") as input_file, destination.open("w", encoding="utf-8", newline="") as output_file):
        for line in input_file:
            lineNum+=1;
            #line0 = line.strip(); # there may be indentation spaces but still they are not observed
            if (line.startswith(searchHeader)): # we encountered fragment of header of block
                if (nowInsideBlock): # we were currently inside a block, and encountered start of another block
                    for stored_line in currentBlockLines: # output preserved lines
                        output_file.write(stored_line);
                    nowInsideBlock = True; # intentionally!
                    if (currentHexX == "" or currentHexY == ""):
                        txt = "block incomplete at line {lineNmm} \n";
                        print(txt.format(lineNmm = lineNum));         
                    else:            
                        txt = "{N1} = {N2} {N3}\r\n"; # attach evaluated Hex statement
                        output_file.write(txt.format(N1=HexName, N2= currentHexX, N3= currentHexY)); # let it be archaic                                        
                else: # we were not in a block so there is nothing to write to output file
                    nowInsideBlock = True;
                currentHexX = "";
                currentHexY = "";
                currentBlockLines.clear();
                currentBlockLines.append(line);                
            else: #this is some other line, not header of block
                if (nowInsideBlock): # inside of block
                    lineComponents = line.split("=",1);                        
                    if (len(lineComponents)==2):
                        if (lineComponents[0].strip() == HexXName):
                            currentHexX = lineComponents[1].strip();
                        elif (lineComponents[0].strip() == HexYName):
                            currentHexY = lineComponents[1].strip();
                        else:
                            currentBlockLines.append(line);
                    else:
                        txt = "problem when reading HexX or HexY at line {lineNmm} \n";
                        print(txt.format(lineNmm = lineNum));                    
                else: # outside of block - write obtained line directly into destination file
                    output_file.write(line);
        
        for stored_line in currentBlockLines: # output preserved lines
            output_file.write(stored_line);        
        if (currentHexX == "" or currentHexY == ""):
            txt = "block incomplete at line {lineNmm} \n";
            print(txt.format(lineNmm = lineNum));         
        else:
            txt = "{N1} = {N2} {N3}\r\n"; # attach evaluated Hex statement
            output_file.write(txt.format(N1=HexName, N2= currentHexX, N3= currentHexY));

if __name__ == "__main__":
    basepath = Path(__file__).resolve().parent;
    source_file="slave_camp_main.fomap";    
    destination_file = "slave_camp_main_rw.fomap";
    source_ = basepath / sourcefilepath;
    print(source_);
    print("\n");
    destination_ = basepath / destinationfilepath;
    print(destination_);
    print("\n");
    convert_file(source_, destination_);
    print("All done \n");