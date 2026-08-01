//2.1.
db.createCollection("AUTHOR")
db.createCollection("BOOK")
db.createCollection("MEMBER")
db.createCollection("BOOKAUTHOR")
db.createCollection("BORROWEDBOOKS")

print("Sample data inserted successfully into all five collections.");

//2.2.
db.AUTHOR.insertMany([
{
    authorID: 1,
    firstName: "Siyabonga",
    lastName: "Khoza"
},
{
    authorID: 2,
    firstName: "Mary",
    lastName: "Nkosi"
},
{
    authorID: 3,
    firstName: "Nkosikona",
    lastName: "Mabuza"
}
])
db.BOOK.insertMany([
{
    ISBN: "978000148",
    title: "Database Systems",
    publicationYear: 2027,
    quantity: 10
},
{
    ISBN: "978000712",
    title: "MongoDB Fundamentals",
    publicationYear: 2025,
    quantity: 5
},
{
    ISBN: "978000183",
    title: "Website Development",
    publicationYear: 2027,
    quantity: 8
}
])
db.MEMBER.insertMany([
{
    memberID: 181,
    firstName: "Abdul",
    lastName: "Khan",
    email: "abdul@email.com",
    phoneNo: "0827316829"
},
{
    memberID: 182,
    firstName: "Sarah",
    lastName: "Williams",
    email: "sarah@email.com",
    phoneNo: "0779264528"
},
{
    memberID: 183,
    firstName: "Santos",
    lastName: "Bongs",
    email: "bongs@email.com",
    phoneNo: "0712917293"
}
])
db.BOOKAUTHOR.insertMany([
{
    ISBN: "978000148",
    authorID: 1
},
{
    ISBN: "978000712",
    authorID: 2
},
{
    ISBN: "978000183",
    authorID: 3
}
])
db.BORROWEDBOOKS.insertMany([
{
    dateBorrowed: ISODate("2026-03-12"),
    dueDate: ISODate("2026-10-20"),
    returnDate: ISODate("2026-10-19"),
    fineAmount: 0,
    memberID: 181,
    ISBN: "978000712"
},
{
    dateBorrowed: ISODate("2026-06-17"),
    dueDate: ISODate("2026-09-27"),
    returnDate: ISODate("2026-09-25"),
    fineAmount: 0,
    memberID: 183,
    ISBN: "978000148"
},
{
    dateBorrowed: ISODate("2026-05-01"),
    dueDate: ISODate("2026-11-25"),
    returnDate: ISODate("2026-11-27"),
    fineAmount: 50,
    memberID: 182,
    ISBN: "978000183"
}  
])

print("Sample data inserted successfully into all five collections.");
//2.3.
db.BOOK.find(
{
    publicationYear: { $gt: 2026 }
}
)

//2.4.
    db.BORROWEDBOOKS.aggregate([
{
    $group: {
        _id: null,
        totalRevenue: { $sum: "$fineAmount" }
    }
}
])

//2.5.
db.BORROWEDBOOKS.deleteOne(
{
    memberID: 182,
    fineAmount: 50
}
)

//2.6.
db.BORROWEDBOOKS.aggregate([

{
    $lookup: {
        from: "MEMBER",
        localField: "memberID",
        foreignField: "memberID",
        as: "member"
    }
},

{
    $lookup: {
        from: "BOOK",
        localField: "ISBN",
        foreignField: "ISBN",
        as: "book"
    }
},

{
    $unwind: "$member"
},

{
    $unwind: "$book"
},

{
    $project: {
        _id: 0,
        memberID: "$member.memberID",
        firstName: "$member.firstName",
        lastName: "$member.lastName",
        bookTitle: "$book.title",
        dateBorrowed: 1,
        dueDate: 1,
        returnDate: 1,
        fineAmount: 1
    }
}

])