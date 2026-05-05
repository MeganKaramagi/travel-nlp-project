import streamlit as st
import pandas as pd
from io import BytesIO
from docx import Document

from src.recommender import rank_destinations, get_next_destinations
from src.itinerary import build_itinerary


st.set_page_config(page_title="DORA Travel Assistant", page_icon="🌍", layout="wide")


st.markdown(
    """
    <style>
    .stApp {
        background: #F3EDE2;
        color: #2E2A22;
    }

    .block-container {
        max-width: 980px;
        padding-top: 3rem;
        padding-bottom: 3rem;
    }

    .dora-title {
        font-size: 58px;
        font-weight: 900;
        color: #3D3428;
        margin-bottom: 0px;
        letter-spacing: 1px;
        text-align: center;
    }

    .dora-slogan {
        font-family: "Brush Script MT", cursive;
        font-size: 32px;
        color: #6F8F5F;
        margin-top: -12px;
        margin-bottom: 28px;
        text-align: center;
    }

    .section-card {
        background-color: #FFF8ED;
        padding: 22px 26px;
        border-radius: 20px;
        border: 1px solid #D8C5A7;
        margin-bottom: 28px;
        box-shadow: 0 6px 18px rgba(65, 52, 38, 0.08);
    }

    .small-muted {
        color: #6E6254;
        font-size: 15px;
    }

    .center-text {
        text-align: center;
    }

    textarea {
        background-color: #FFF8ED !important;
        color: #2E2A22 !important;
        border: 1px solid #CDB99C !important;
        border-radius: 16px !important;
        font-size: 16px !important;
    }

    textarea::placeholder {
        color: #8A7A66 !important;
    }

    .stButton > button {
        background-color: #6F8F5F;
        color: white;
        border-radius: 14px;
        border: none;
        padding: 0.65rem 1.2rem;
        font-weight: 700;
        width: 100%;
    }

    .stButton > button:hover {
        background-color: #59764C;
        color: white;
        border: none;
    }

    a {
        color: #8A5A2B !important;
        font-weight: 600;
    }

     h1, h2, h3 {
        color: #2E2A22;
    }

    /* FIX WHITE TEXT ISSUE */
    label, .stMarkdown, .stText, p, span, div {
        color: #2E2A22 !important;
    }

    [data-testid="stWidgetLabel"] {
        color: #2E2A22 !important;
    }

    [data-testid="stWidgetLabel"] p {
        color: #2E2A22 !important;
    }

    /* DROPDOWN TEXT WHITE */
    div[data-baseweb="select"] * {
        color: white !important;
    }

    div[data-baseweb="popover"] * {
        color: white !important;
    }

    /* DOWNLOAD BUTTON TEXT WHITE */
    .stDownloadButton button {
        color: white !important;
    }

    .stDownloadButton button * {
        color: white !important;
    }

    /* GOOGLE MAPS BUTTON TEXT WHITE */
    .stLinkButton a {
        color: white !important;
    }

    .stLinkButton a * {
        color: white !important;
    }

    </style>
    """,
    unsafe_allow_html=True
)


def itinerary_to_text(trip):
    lines = [
        f"DORA Itinerary for {trip['destination']}",
        f"Days: {trip['days']}",
        f"Travelers: {trip['people']}",
        f"Traveling with kids: {'Yes' if trip.get('kids') else 'No'}",
        f"Estimated activity cost: ${trip['estimated_total_cost']}",
        ""
    ]

    for day in trip["itinerary"]:
        lines.append(f"Day {day['day']}")
        for activity in day["activities"]:
            lines.append(
                f"{activity['time']}: {activity['place']} | "
                f"Rating: {activity['rating']} | "
                f"Reviews: {activity['reviews']} | "
                f"Cost per person: ${activity['estimated_cost_per_person']}"
            )
            lines.append(f"Address: {activity['address']}")
            lines.append(f"Maps: {activity['maps_link']}")
        lines.append("")

    return "\n".join(lines)


def itinerary_to_docx(trip):
    document = Document()
    document.add_heading(f"DORA Itinerary for {trip['destination']}", level=1)

    document.add_paragraph(f"Days: {trip['days']}")
    document.add_paragraph(f"Travelers: {trip['people']}")
    document.add_paragraph(f"Traveling with kids: {'Yes' if trip.get('kids') else 'No'}")
    document.add_paragraph(f"Estimated activity cost: ${trip['estimated_total_cost']}")

    for day in trip["itinerary"]:
        document.add_heading(f"Day {day['day']}", level=2)

        for activity in day["activities"]:
            document.add_paragraph(f"{activity['time']}: {activity['place']}", style="List Bullet")
            document.add_paragraph(f"Rating: {activity['rating']}")
            document.add_paragraph(f"Reviews: {activity['reviews']}")
            document.add_paragraph(f"Estimated cost per person: ${activity['estimated_cost_per_person']}")
            document.add_paragraph(f"Address: {activity['address']}")
            document.add_paragraph(f"Google Maps: {activity['maps_link']}")

    buffer = BytesIO()
    document.save(buffer)
    buffer.seek(0)
    return buffer


def get_map_data(trip):
    points = []

    for day in trip["itinerary"]:
        for activity in day["activities"]:
            if activity.get("latitude") and activity.get("longitude"):
                points.append({
                    "lat": activity["latitude"],
                    "lon": activity["longitude"]
                })

    return pd.DataFrame(points)


if "destination_options" not in st.session_state:
    st.session_state.destination_options = []

if "offset" not in st.session_state:
    st.session_state.offset = 0

if "saved_itineraries" not in st.session_state:
    st.session_state.saved_itineraries = []

if "selected_view" not in st.session_state:
    st.session_state.selected_view = None


st.markdown('<div class="dora-title">DORA</div>', unsafe_allow_html=True)
st.markdown('<div class="dora-slogan">exploring together</div>', unsafe_allow_html=True)

st.markdown(
    """
    <div class="section-card">
    <b>Popular travel ideas</b><br>
    <span class="small-muted">
    Start with inspiration like
    <a href="https://www.google.com/maps/search/top+beaches+in+Bali" target="_blank">Bali beaches</a>,
    <a href="https://www.google.com/maps/search/rooftop+bars+in+Dubai" target="_blank">Dubai rooftop lounges</a>,
    <a href="https://www.google.com/maps/search/scenic+places+in+Santorini" target="_blank">Santorini views</a>,
    <a href="https://www.google.com/maps/search/temples+in+Kyoto" target="_blank">Kyoto temples</a>,
    and
    <a href="https://www.google.com/maps/search/beach+clubs+in+Phuket" target="_blank">Phuket beach clubs</a>.
    </span>
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown('<h2 class="center-text">Tell DORA what kind of trip you want</h2>', unsafe_allow_html=True)

left_space, center_col, right_space = st.columns([1, 4, 1])

with center_col:
    user_text = st.text_area(
        "Describe your ideal trip",
        placeholder="Example: I want rooftop beaches and beautiful scenery",
        height=120
    )

    box1, box2, box3 = st.columns(3)

    with box1:
        days = st.number_input("Days", min_value=1, max_value=14, value=3)

    with box2:
        people = st.number_input("Travelers", min_value=1, max_value=20, value=1)

    with box3:
        kids = st.checkbox("Traveling with kids")

    button_col1, button_col2 = st.columns(2)

    with button_col1:
        generate_matches = st.button("Generate destination matches")

    with button_col2:
        regenerate = st.button("Regenerate options")


if generate_matches:
    if user_text.strip():
        st.session_state.offset = 0
        st.session_state.destination_options = rank_destinations(
            user_text=user_text,
            limit=4,
            offset=0
        )
    else:
        st.warning("Please describe your ideal trip first.")


if regenerate:
    if user_text.strip():
        new_results, new_offset = get_next_destinations(
            user_text=user_text,
            current_offset=st.session_state.offset,
            limit=4
        )
        st.session_state.destination_options = new_results
        st.session_state.offset = new_offset
    else:
        st.warning("Please describe your ideal trip first.")


if st.session_state.destination_options:
    st.divider()
    st.subheader("Based on your interests, your best matches are")

    for i, option in enumerate(st.session_state.destination_options, start=1):
        st.write(f"**{i}. {option['destination']}**")
        st.write(option["reason"])

    destination_names = [
        option["destination"] for option in st.session_state.destination_options
    ]

    selected_destination = st.selectbox(
        "Choose one destination to generate your itinerary",
        destination_names
    )

    if st.button("Generate itinerary"):
        with st.spinner("DORA is building your itinerary using real places..."):
            itinerary = build_itinerary(
                user_text=user_text,
                destination=selected_destination,
                days=int(days),
                people=int(people)
            )

            itinerary["kids"] = kids
            st.session_state.saved_itineraries.append(itinerary)

        st.success("Itinerary added.")


if st.session_state.saved_itineraries:
    st.divider()
    st.subheader("Saved Itineraries")

    trips = st.session_state.saved_itineraries
    card_columns = st.columns(3)

    for index, trip in enumerate(trips):
        with card_columns[index % 3]:
            with st.container(border=True):
                st.markdown(f"### {trip['destination']}")
                st.write(f"**Travelers:** {trip['people']}")
                st.write(f"**Days:** {trip['days']}")
                st.write(f"**Kids:** {'Yes' if trip.get('kids') else 'No'}")
                st.write(f"**Estimated cost:** ${trip['estimated_total_cost']}")

                view_col, delete_col = st.columns(2)

                with view_col:
                    if st.button("View", key=f"view_{index}"):
                        st.session_state.selected_view = index

                with delete_col:
                    if st.button("Delete", key=f"delete_{index}"):
                        st.session_state.saved_itineraries.pop(index)
                        st.session_state.selected_view = None
                        st.rerun()


if (
    st.session_state.selected_view is not None
    and st.session_state.selected_view < len(st.session_state.saved_itineraries)
):
    trip = st.session_state.saved_itineraries[st.session_state.selected_view]

    st.divider()
    st.subheader(f"Viewing itinerary for {trip['destination']}")

    txt_data = itinerary_to_text(trip)
    docx_data = itinerary_to_docx(trip)

    download_col1, download_col2 = st.columns(2)

    with download_col1:
        st.download_button(
            "Download TXT",
            data=txt_data,
            file_name=f"{trip['destination'].replace(',', '').replace(' ', '_')}_itinerary.txt",
            mime="text/plain"
        )

    with download_col2:
        st.download_button(
            "Download DOCX",
            data=docx_data,
            file_name=f"{trip['destination'].replace(',', '').replace(' ', '_')}_itinerary.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
        )



    for day in trip["itinerary"]:
        st.markdown(f"### Day {day['day']}")

        for activity in day["activities"]:
            with st.container(border=True):
                st.write(f"**{activity['time']}: {activity['place']}**")
                st.write(
                    f"Rating: {activity['rating']} | "
                    f"Reviews: {activity['reviews']} | "
                    f"Estimated cost per person: ${activity['estimated_cost_per_person']}"
                )
                st.write(activity["address"])

                if activity["maps_link"]:
                    st.link_button("Open in Google Maps", activity["maps_link"])