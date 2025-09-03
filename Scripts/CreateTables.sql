CREATE TABLE Grids (
    GridID INT IDENTITY(1,1) PRIMARY KEY,
    GridName NVARCHAR(50) NOT NULL
)

GO
INSERT INTO Grids (GridName) VALUES ('Grid1'), ('Grid2'), ('Grid3')
SELECT * FROM Grids

GO
CREATE TABLE GridRegions (
    RegionID INT IDENTITY(1,1) PRIMARY KEY,
    RegionName NVARCHAR(50) NOT NULL,
    GridID INT NOT NULL FOREIGN KEY REFERENCES Grids(GridID)
)
GO
INSERT INTO GridRegions (RegionName, GridID)
SELECT RegionName, GridID
FROM (
    VALUES ('Region1', 1), ('Region2', 1), ('Region3', 1),
           ('Region1', 2), ('Region2', 2), ('Region3', 2),
           ('Region1', 3), ('Region2', 3), ('Region3', 3)
) v(RegionName, GridID);
GO
SELECT * FROM GridRegions
GO
CREATE TABLE GridNodes (
    NodeID INT IDENTITY(1,1) PRIMARY KEY,
    NodeName NVARCHAR(50) NOT NULL,
    RegionID INT NOT NULL FOREIGN KEY REFERENCES GridRegions(RegionID)
)
GO
INSERT INTO GridNodes (NodeName, RegionID)
SELECT NodeName, RegionID
FROM (
    VALUES ('Node1', 1), ('Node2', 1), ('Node3', 1),
           ('Node1', 2), ('Node2', 2), ('Node3', 2),
           ('Node1', 3), ('Node2', 3), ('Node3', 3),
           ('Node1', 4), ('Node2', 4), ('Node3', 4),
           ('Node1', 5), ('Node2', 5), ('Node3', 5),
           ('Node1', 6), ('Node2', 6), ('Node3', 6),
           ('Node1', 7), ('Node2', 7), ('Node3', 7),
           ('Node1', 8), ('Node2', 8), ('Node3', 8),
           ('Node1', 9), ('Node2', 9), ('Node3', 9)
) v(NodeName, RegionID);
GO
SELECT * FROM GridNodes

GO
CREATE TABLE Measures (
    MeasureID INT IDENTITY(1,1) PRIMARY KEY,
    NodeID INT NOT NULL FOREIGN KEY REFERENCES GridNodes(NodeID),
    TargetTimestamp DATETIME NOT NULL,      
    CollectedTimestamp DATETIME NOT NULL,   
    Value FLOAT NOT NULL
)
GO
SELECT * FROM Measures