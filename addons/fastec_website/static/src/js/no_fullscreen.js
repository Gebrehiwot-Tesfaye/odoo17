/** @odoo-module **/

import publicWidget from '@web/legacy/js/public/public_widget';

publicWidget.registry.websiteSlidesCourseSlidesList.include({
    _updateHref: function () {
        // Überschreibt die Originalfunktion, um KEIN fullscreen=1 hinzuzufügen
        this.$(".o_wslides_js_slides_list_slide_link").each(function () {
            // Optional: Falls alte URLs mit fullscreen=1 vorhanden sind, entfernen
            let href = $(this).attr('href');
            if (href && href.includes('fullscreen=1')) {
                href = href.replace
                    .replace('?fullscreen=1&', '?')   // falls fullscreen mitten in der Query steht
                    .replace('&fullscreen=1', '')     // falls fullscreen am Ende steht
                    .replace('?fullscreen=1', '');    // falls fullscreen das einzige Query-Argument war;
                $(this).attr('href', href);
            }
        });
    },
});
