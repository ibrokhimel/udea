---
source_file: "UDE4001CM Software Design/04 TW 4/tw4_software_design_dfd_practice.pdf"
module: "UDE4001CM Software Design"
week: "04 TW 4"
type: pdf
info: "5 pages"
sha256: b65224019ebfd7b155a2d29230df9c6bc88c1e0f2eec1c10d91ac699cff4cf62
---

# tw4_software_design_dfd_practice.pdf



### Page 1

Software Design
DFD Practice
Khusanbek Gafurov, Msc.
Fall, 2026

### Page 2

Spotify – Data Flow Diagram
• The Spotify Music Streaming System allows users to register, log in, search
for songs, artists, and albums, stream music, create and manage playlists, 
and receive personalized music recommendations. The system processes 
user requests, retrieves music information from the music database, 
streams audio content, and stores user information, playlists, and listening 
history in appropriate databases. It also analyzes users’ listening activities 
and preferences to provide personalized recommendations. Additionally, 
the system manages Premium subscriptions by communicating with an 
external payment gateway to process payments and update subscription 
status. Artists and content providers supply music files and metadata, 
while advertisers provide advertisements for eligible users. The Data Flow 
Diagram (DFD) illustrates how data moves between users, system 
processes, external entities, and data stores to support Spotify’s music 
streaming services.

### Page 3

1.1
Register user
User
Music data store
Artist
Payment gateway
Advertiser
1.2
Process requests
1.3
Manage streams
1.4
Process payments
Streams data store
Payment data store
Ads data store

### Page 4

1.1
Manage user
User
Music data store
Artist
Payment gateway
Advertiser
1.2
Search music
1.3
Stream music
1.4
Manage playlist
Streams data store
Subscriptions data
Recommendations data
User data store
Playlist data store
Listening hist data
1.5
Manage recomm
1.6
Manage subscrip

### Page 5

1.3
Manage user
User
Music data store
Artist
Payment gateway
Advertiser
1.2
Search music
1.6
Stream music
1.7
Manage playlist
Streams data store
Subscriptions data
User data store
Playlist data store
Listening hist data
1.5
Manage recomm
1.4
Manage subscrip
Recomms data
User info
User data
Search 
output
Payment 
request
Subs info
Ads info
History info
Playlist info
User info
Stream data
Stream 
source
Recomm 
input
Recomm 
data
List 
history
1.1
Process history
Search input