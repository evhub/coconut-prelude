#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7cc5143e

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/Feed/Query.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Feed.Query (the feed package): what any kind of feed, or an item of one, says.

    [title for item in feedItems(feed) for title in getItemTitle(item).__toList__()]

Each function finds what it's named after wherever the kind of feed keeps it, and is
Nothing if it isn't there.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



from prelude.base.classes import asTypeOf  #10 (line in Coconut source)
from prelude.base.feeds import allText  #11 (line in Coconut source)
from prelude.base.feeds import findChild  #11 (line in Coconut source)
from prelude.base.feeds import findElement  #11 (line in Coconut source)
from prelude.base.feeds import findElements  #11 (line in Coconut source)
from prelude.base.feeds import readInt  #11 (line in Coconut source)
from prelude.base.types import either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #13 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #13 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #13 (line in Coconut source)
from prelude.Data.Time import defaultTimeLocale  #14 (line in Coconut source)
from prelude.Data.Time import parseTimeM  #14 (line in Coconut source)
from prelude.Data.Time import rfc822DateFormat  #14 (line in Coconut source)
from prelude.Data.Time import UTCTime  #14 (line in Coconut source)
from prelude.Data.XML.Types import attributeText  #20 (line in Coconut source)
from prelude.Data.XML.Types import Element  #20 (line in Coconut source)
import prelude.Text.Atom.Feed as _Atom  #21 (line in Coconut source)
from prelude.Text.Atom.Feed import EntryContent  #22 (line in Coconut source)
from prelude.Text.Atom.Feed import ExternalContent  #22 (line in Coconut source)
from prelude.Text.Atom.Feed import HTMLContent  #22 (line in Coconut source)
from prelude.Text.Atom.Feed import HTMLString  #22 (line in Coconut source)
from prelude.Text.Atom.Feed import MixedContent  #22 (line in Coconut source)
from prelude.Text.Atom.Feed import PlainContent  #22 (line in Coconut source)
from prelude.Text.Atom.Feed import TextContent  #22 (line in Coconut source)
from prelude.Text.Atom.Feed import TextString  #22 (line in Coconut source)
from prelude.Text.Atom.Feed import XHTMLContent  #22 (line in Coconut source)
from prelude.Text.Atom.Feed import XHTMLString  #22 (line in Coconut source)
from prelude.Text.Atom.Feed.Export import atomName  #34 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Creator  #35 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Date  #35 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Identifier  #35 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Language  #35 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Relation  #35 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Rights  #35 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Source  #35 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Subject  #35 (line in Coconut source)
from prelude.Text.DublinCore.Types import DCInfo  #35 (line in Coconut source)
from prelude.Text.DublinCore.Types import DCItem  #35 (line in Coconut source)
from prelude.Text.Feed.Types import AtomFeed  #47 (line in Coconut source)
from prelude.Text.Feed.Types import AtomItem  #47 (line in Coconut source)
from prelude.Text.Feed.Types import Feed  #47 (line in Coconut source)
from prelude.Text.Feed.Types import Item  #47 (line in Coconut source)
from prelude.Text.Feed.Types import RSS1Feed  #47 (line in Coconut source)
from prelude.Text.Feed.Types import RSS1Item  #47 (line in Coconut source)
from prelude.Text.Feed.Types import RSSFeed  #47 (line in Coconut source)
from prelude.Text.Feed.Types import RSSItem  #47 (line in Coconut source)
from prelude.Text.Feed.Types import XMLFeed  #47 (line in Coconut source)
from prelude.Text.Feed.Types import XMLItem  #47 (line in Coconut source)
from prelude.Text.RSS1.Utils import conName  #59 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #61 (line in Coconut source)
if TYPE_CHECKING:  #61 (line in Coconut source)
    FeedGetter = _coconut.TypeAliasType("FeedGetter", '_coconut.typing.Callable[[Feed], Maybe[_coconut_typevar_A_0]]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    FeedGetter = _coconut_type_alias('FeedGetter', '_coconut.typing.Callable[[Feed], Maybe[_coconut_typevar_A_0]]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #61 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #62 (line in Coconut source)
if TYPE_CHECKING:  #62 (line in Coconut source)
    ItemGetter = _coconut.TypeAliasType("ItemGetter", '_coconut.typing.Callable[[Item], Maybe[_coconut_typevar_A_1]]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #62 (line in Coconut source)
else:  #62 (line in Coconut source)
    ItemGetter = _coconut_type_alias('ItemGetter', '_coconut.typing.Callable[[Item], Maybe[_coconut_typevar_A_1]]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #62 (line in Coconut source)



# Looking into each kind of thing:


@_coconut_tco  #68 (line in Coconut source)
def _dublin_core(info: DCInfo, items: _coconut.typing.Sequence[DCItem]) -> Maybe[str]:  #68 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)(  #68 (line in Coconut source)
        [item.dcText for item in items if item.dcElt == info])  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dublin_core)  #68 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _rel(link: _Atom.Link) -> str:  #73 (line in Coconut source)
    """A link's relation, which is that it's an alternate if it doesn't say."""  #74 (line in Coconut source)
    return _coconut_tail_call_of(maybe)("alternate", _coconut_partial(either, ident, ident), link.linkRel)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rel)  #73 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def _links(rel: str, links: _coconut.typing.Sequence[_Atom.Link]) -> Maybe[_Atom.Link]:  #78 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)(  #78 (line in Coconut source)
        [link for link in links if _rel(link) == rel])  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_links)  #78 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _html_link(links: _coconut.typing.Sequence[_Atom.Link]) -> Maybe[str]:  #83 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)([  #83 (line in Coconut source)
        link.linkHref for link in links  #84 (line in Coconut source)
        if _rel(link) == "alternate" and maybe(True, ((lambda _coconut_obj: _coconut_obj.endswith("html")) if TYPE_CHECKING else _coconut.operator.methodcaller("endswith", "html")), link.linkType)])  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html_link)  #83 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _child_text(name: str, element: Element) -> Maybe[str]:  #89 (line in Coconut source)
    return _coconut_tail_call_of(findChild(atomName(name), element).__fmap__)(allText)  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_child_text)  #89 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _found_text(name: str, element: Element) -> Maybe[str]:  #94 (line in Coconut source)
    return _coconut_tail_call_of(findElement(name, element).__fmap__)(allText)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found_text)  #94 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def _anywhere(name: str, atom_name: str, element: Element) -> Maybe[str]:  #99 (line in Coconut source)
    """The text of an element that's named as RSS does, or else as Atom does."""  #100 (line in Coconut source)
    return _coconut_tail_call_of(_found_text(name, element).__alt__)(  #101 (line in Coconut source)
        findElement(atomName(atom_name), element).__fmap__(allText))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_anywhere)  #99 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def _in_channel(  #106 (line in Coconut source)
    rss: _coconut.typing.Callable[[Element], Maybe[_coconut_typevar_A_2]],  #107 (line in Coconut source)
    atom: _coconut.typing.Callable[[Element], Maybe[_coconut_typevar_A_2]],  #108 (line in Coconut source)
    element: Element  #109 (line in Coconut source)
    ) -> Maybe[_coconut_typevar_A_2]:  #110 (line in Coconut source)
    """What's in a feed's channel, or, if it has none, in the feed as if it's Atom's."""  #111 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(atom(element), rss, findElement("channel", element))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_channel)  #106 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _channel_text(  #115 (line in Coconut source)
    name: str,  #116 (line in Coconut source)
    atom_name: str,  #117 (line in Coconut source)
    element: Element  #118 (line in Coconut source)
    ) -> Maybe[str]:  #119 (line in Coconut source)
    return _coconut_tail_call_of(_in_channel)(_coconut_partial(  #119 (line in Coconut source)
        _found_text, name), _coconut_partial(_child_text, atom_name), element)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_channel_text)  #115 (line in Coconut source)


if TYPE_CHECKING:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def contentToStr(content: TextContent) -> str:  #124 (line in Coconut source)
        """
    contentToStr :: TextContent -> Text
    -- the text in it; HTML is as it's written
    """  #124 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #124 (line in Coconut source)
            if _coconut.isinstance(content, _coconut.unhandled_data_type(TextString, 1)[0] or TextString) or _coconut.isinstance(content, _coconut.unhandled_data_type(HTMLString, 1)[0] or HTMLString) or _coconut.isinstance(content, _coconut.unhandled_data_type(XHTMLString, 1)[0] or XHTMLString):  #124 (line in Coconut source)
                pass  #124 (line in Coconut source)
            else:  #124 (line in Coconut source)
                _coconut.match_must_be_total(content)  #124 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, TextString, 'TextString', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, HTMLString, 'HTMLString', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, XHTMLString, 'XHTMLString', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
        if _coconut.isinstance(content, TextString):  #130 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(TextString)(content))[0]  #130 (line in Coconut source)
            return text  #130 (line in Coconut source)
        if _coconut.isinstance(content, HTMLString):  #131 (line in Coconut source)
            html = _coconut.data_fields_tuple(_coconut.fields_of(HTMLString)(content))[0]  #131 (line in Coconut source)
            return html  #131 (line in Coconut source)
        if _coconut.isinstance(content, XHTMLString):  #132 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XHTMLString)(content))[0]  #132 (line in Coconut source)
            return allText(element)  #132 (line in Coconut source)


        raise _coconut.NotImplementedError  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'TextContent', "return": 'str'})  #124 (line in Coconut source)
    def contentToStr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #124 (line in Coconut source)
        """
    contentToStr :: TextContent -> Text
    -- the text in it; HTML is as it's written
    """  #124 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #124 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #124 (line in Coconut source)
        if not _coconut_match_check_0:  #130 (line in Coconut source)
            if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TextString if TYPE_CHECKING or _coconut_type(TextString) is _coconut_type else _coconut_checkable(TextString)):  #130 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, TextString, 'TextString', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_1[0]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_0 = True  #130 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #130 (line in Coconut source)
                        _coconut_match_check_0 = None  #130 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, TextString, 'TextString', 1, ())  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                text = _coconut_match_set_name_text  #130 (line in Coconut source)

                return text  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            if _coconut_match_args_len == 1:  #131 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, HTMLString if TYPE_CHECKING or _coconut_type(HTMLString) is _coconut_type else _coconut_checkable(HTMLString)):  #131 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, HTMLString, 'HTMLString', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_html = _coconut_match_temp_3[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_0 = True  #131 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #131 (line in Coconut source)
                        _coconut_match_check_0 = None  #131 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, HTMLString, 'HTMLString', 1, ())  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                html = _coconut_match_set_name_html  #131 (line in Coconut source)

                return html  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #132 (line in Coconut source)
            if _coconut_match_args_len == 1:  #132 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #132 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, XHTMLString if TYPE_CHECKING or _coconut_type(XHTMLString) is _coconut_type else _coconut_checkable(XHTMLString)):  #132 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, XHTMLString, 'XHTMLString', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #132 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_5[0]  #132 (line in Coconut source)
                        if not _coconut_match_kwargs:  #132 (line in Coconut source)
                            _coconut_match_check_0 = True  #132 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #132 (line in Coconut source)
                        _coconut_match_check_0 = None  #132 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, XHTMLString, 'XHTMLString', 1, ())  #132 (line in Coconut source)
            if _coconut_match_check_0:  #132 (line in Coconut source)
                element = _coconut_match_set_name_element  #132 (line in Coconut source)

                return _coconut_tail_call_of(allText)(element)  #132 (line in Coconut source)



        if not _coconut_match_check_0:  #124 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def contentToStr', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #124 (line in Coconut source)




if TYPE_CHECKING:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    def _entry_text(content: EntryContent) -> str:  #135 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #135 (line in Coconut source)
            if _coconut.isinstance(content, _coconut.unhandled_data_type(PlainContent, 1)[0] or PlainContent) or _coconut.isinstance(content, _coconut.unhandled_data_type(HTMLContent, 1)[0] or HTMLContent) or _coconut.isinstance(content, _coconut.unhandled_data_type(XHTMLContent, 1)[0] or XHTMLContent) or _coconut.isinstance(content, _coconut.unhandled_data_type(MixedContent, 2)[0] or MixedContent) or _coconut.isinstance(content, _coconut.unhandled_data_type(ExternalContent, 2)[0] or ExternalContent):  #135 (line in Coconut source)
                pass  #135 (line in Coconut source)
            else:  #135 (line in Coconut source)
                _coconut.match_must_be_total(content)  #135 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, PlainContent, 'PlainContent', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, HTMLContent, 'HTMLContent', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, XHTMLContent, 'XHTMLContent', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, MixedContent, 'MixedContent', 2)  # type: _coconut_matched_fields  #140 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, ExternalContent, 'ExternalContent', 2)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        if _coconut.isinstance(content, PlainContent):  #137 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(PlainContent)(content))[0]  #137 (line in Coconut source)
            return text  #137 (line in Coconut source)
        if _coconut.isinstance(content, HTMLContent):  #138 (line in Coconut source)
            html = _coconut.data_fields_tuple(_coconut.fields_of(HTMLContent)(content))[0]  #138 (line in Coconut source)
            return html  #138 (line in Coconut source)
        if _coconut.isinstance(content, XHTMLContent):  #139 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XHTMLContent)(content))[0]  #139 (line in Coconut source)
            return allText(element)  #139 (line in Coconut source)
        if _coconut.isinstance(content, MixedContent):  #140 (line in Coconut source)
            nodes = _coconut.data_fields_tuple(_coconut.fields_of(MixedContent)(content))[1]  #140 (line in Coconut source)
            return allText(Element(atomName("content"), (), nodes))  #140 (line in Coconut source)
        if _coconut.isinstance(content, ExternalContent):  #141 (line in Coconut source)
            uri = _coconut.data_fields_tuple(_coconut.fields_of(ExternalContent)(content))[1]  #141 (line in Coconut source)
            return uri  #141 (line in Coconut source)


        # Feeds:


        raise _coconut.NotImplementedError  #135 (line in Coconut source)
else:  #135 (line in Coconut source)
    @_coconut_tco  #135 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'EntryContent', "return": 'str'})  #135 (line in Coconut source)
    def _entry_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        if not _coconut_match_check_1:  #137 (line in Coconut source)
            if _coconut_match_args_len == 1:  #137 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #137 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, PlainContent if TYPE_CHECKING or _coconut_type(PlainContent) is _coconut_type else _coconut_checkable(PlainContent)):  #137 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, PlainContent, 'PlainContent', 1)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #137 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_7[0]  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_1 = True  #137 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #137 (line in Coconut source)
                        _coconut_match_check_1 = None  #137 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, PlainContent, 'PlainContent', 1, ())  #137 (line in Coconut source)
            if _coconut_match_check_1:  #137 (line in Coconut source)
                text = _coconut_match_set_name_text  #137 (line in Coconut source)

                return text  #137 (line in Coconut source)

        if not _coconut_match_check_1:  #138 (line in Coconut source)
            if _coconut_match_args_len == 1:  #138 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #138 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, HTMLContent if TYPE_CHECKING or _coconut_type(HTMLContent) is _coconut_type else _coconut_checkable(HTMLContent)):  #138 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, HTMLContent, 'HTMLContent', 1)  # type: _coconut_matched_fields  #138 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #138 (line in Coconut source)
                        _coconut_match_set_name_html = _coconut_match_temp_9[0]  #138 (line in Coconut source)
                        if not _coconut_match_kwargs:  #138 (line in Coconut source)
                            _coconut_match_check_1 = True  #138 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #138 (line in Coconut source)
                        _coconut_match_check_1 = None  #138 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, HTMLContent, 'HTMLContent', 1, ())  #138 (line in Coconut source)
            if _coconut_match_check_1:  #138 (line in Coconut source)
                html = _coconut_match_set_name_html  #138 (line in Coconut source)

                return html  #138 (line in Coconut source)

        if not _coconut_match_check_1:  #139 (line in Coconut source)
            if _coconut_match_args_len == 1:  #139 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, XHTMLContent if TYPE_CHECKING or _coconut_type(XHTMLContent) is _coconut_type else _coconut_checkable(XHTMLContent)):  #139 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, XHTMLContent, 'XHTMLContent', 1)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_11[0]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_1 = True  #139 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #139 (line in Coconut source)
                        _coconut_match_check_1 = None  #139 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, XHTMLContent, 'XHTMLContent', 1, ())  #139 (line in Coconut source)
            if _coconut_match_check_1:  #139 (line in Coconut source)
                element = _coconut_match_set_name_element  #139 (line in Coconut source)

                return _coconut_tail_call_of(allText)(element)  #139 (line in Coconut source)

        if not _coconut_match_check_1:  #140 (line in Coconut source)
            if _coconut_match_args_len == 1:  #140 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, MixedContent if TYPE_CHECKING or _coconut_type(MixedContent) is _coconut_type else _coconut_checkable(MixedContent)):  #140 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, MixedContent, 'MixedContent', 2)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_nodes = _coconut_match_temp_13[1]  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_1 = True  #140 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #140 (line in Coconut source)
                        _coconut_match_check_1 = None  #140 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, MixedContent, 'MixedContent', 2, ())  #140 (line in Coconut source)
            if _coconut_match_check_1:  #140 (line in Coconut source)
                nodes = _coconut_match_set_name_nodes  #140 (line in Coconut source)

                return _coconut_tail_call_of(allText)(Element(atomName("content"), (), nodes))  #140 (line in Coconut source)

        if not _coconut_match_check_1:  #141 (line in Coconut source)
            if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #141 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, ExternalContent if TYPE_CHECKING or _coconut_type(ExternalContent) is _coconut_type else _coconut_checkable(ExternalContent)):  #141 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, ExternalContent, 'ExternalContent', 2)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #141 (line in Coconut source)
                        _coconut_match_set_name_uri = _coconut_match_temp_15[1]  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_1 = True  #141 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #141 (line in Coconut source)
                        _coconut_match_check_1 = None  #141 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, ExternalContent, 'ExternalContent', 2, ())  #141 (line in Coconut source)
            if _coconut_match_check_1:  #141 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #141 (line in Coconut source)

                return uri  #141 (line in Coconut source)






        if not _coconut_match_check_1:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _entry_text', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #135 (line in Coconut source)




if TYPE_CHECKING:  #147 (line in Coconut source)
    def feedItems(feed: Feed) -> _coconut.typing.Sequence[Item]:  #147 (line in Coconut source)
        """
    feedItems :: Feed -> [Item]
    """  #147 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #147 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #147 (line in Coconut source)
                pass  #147 (line in Coconut source)
            else:  #147 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #147 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #152 (line in Coconut source)
            _coconut_case_f_0 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #152 (line in Coconut source)
            return [*map(AtomItem, _coconut_case_f_0.feedEntries),]  #152 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #153 (line in Coconut source)
            _coconut_case_f_1 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #153 (line in Coconut source)
            return [*map(RSSItem, _coconut_case_f_1.rssChannel.rssItems),]  #153 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #154 (line in Coconut source)
            _coconut_case_f_2 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #154 (line in Coconut source)
            return [*map(RSS1Item, _coconut_case_f_2.feedItems),]  #154 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #155 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #155 (line in Coconut source)
            return [*map(  #155 (line in Coconut source)
                XMLItem,  #156 (line in Coconut source)
                findElements("item", element) or findElements(atomName("entry"), element)),]  #157 (line in Coconut source)


        #: getFeedItems :: Feed -> [Item]
        raise _coconut.NotImplementedError  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    @_coconut_match_params('1 feed', {"feed": 'Feed', "return": '_coconut.typing.Sequence[Item]'})  #147 (line in Coconut source)
    def feedItems(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)
        """
    feedItems :: Feed -> [Item]
    """  #147 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        if not _coconut_match_check_2:  #152 (line in Coconut source)
            if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #152 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #152 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #152 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_17[0]  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_2 = True  #152 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #152 (line in Coconut source)
                        _coconut_match_check_2 = None  #152 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_16, AtomFeed, 'AtomFeed', 1, ())  #152 (line in Coconut source)
            if _coconut_match_check_2:  #152 (line in Coconut source)
                f = _coconut_match_set_name_f  #152 (line in Coconut source)

                return [*map(AtomItem, f.feedEntries),]  #152 (line in Coconut source)

        if not _coconut_match_check_2:  #153 (line in Coconut source)
            if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #153 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #153 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #153 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_19[0]  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_2 = True  #153 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #153 (line in Coconut source)
                        _coconut_match_check_2 = None  #153 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_18, RSSFeed, 'RSSFeed', 1, ())  #153 (line in Coconut source)
            if _coconut_match_check_2:  #153 (line in Coconut source)
                f = _coconut_match_set_name_f  #153 (line in Coconut source)

                return [*map(RSSItem, f.rssChannel.rssItems),]  #153 (line in Coconut source)

        if not _coconut_match_check_2:  #154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #154 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #154 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_21[0]  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_2 = True  #154 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #154 (line in Coconut source)
                        _coconut_match_check_2 = None  #154 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_20, RSS1Feed, 'RSS1Feed', 1, ())  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)
                f = _coconut_match_set_name_f  #154 (line in Coconut source)

                return [*map(RSS1Item, f.feedItems),]  #154 (line in Coconut source)

        if not _coconut_match_check_2:  #155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #155 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #155 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_23[0]  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_2 = True  #155 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #155 (line in Coconut source)
                        _coconut_match_check_2 = None  #155 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_22, XMLFeed, 'XMLFeed', 1, ())  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)
                element = _coconut_match_set_name_element  #155 (line in Coconut source)

                return [*map(  #155 (line in Coconut source)
                    XMLItem,  #156 (line in Coconut source)
                    findElements("item", element) or findElements(atomName("entry"), element)),]  #157 (line in Coconut source)




        if not _coconut_match_check_2:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def feedItems', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #147 (line in Coconut source)




getFeedItems: _coconut.typing.Callable[[Feed], _coconut.typing.Sequence[Item]] = feedItems  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def getFeedAuthor(feed: Feed) -> Maybe[str]:  #165 (line in Coconut source)
        """
    getFeedAuthor :: FeedGetter Text
    """  #165 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #165 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #165 (line in Coconut source)
                pass  #165 (line in Coconut source)
            else:  #165 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #165 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #170 (line in Coconut source)
            _coconut_case_f_3 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #170 (line in Coconut source)
            return listToMaybe([*map(((lambda _coconut_obj: _coconut_obj.personName) if TYPE_CHECKING else _coconut.operator.attrgetter("personName")), _coconut_case_f_3.feedAuthors),])  #170 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #171 (line in Coconut source)
            _coconut_case_f_4 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #171 (line in Coconut source)
            return _coconut_case_f_4.rssChannel.rssEditor  #171 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #172 (line in Coconut source)
            _coconut_case_f_5 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #172 (line in Coconut source)
            return _dublin_core(DC_Creator(), _coconut_case_f_5.feedChannel.channelDC)  #172 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #173 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #173 (line in Coconut source)
            return _in_channel(  #173 (line in Coconut source)
                lambda channel: _found_text("managingEditor", channel).__alt__(  #174 (line in Coconut source)
                    _found_text("editor", channel)),  #175 (line in Coconut source)
                _atom_author,  #177 (line in Coconut source)
                element)  #178 (line in Coconut source)


        raise _coconut.NotImplementedError  #165 (line in Coconut source)
else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('1 feed', {"feed": 'Feed', "return": 'Maybe[str]'})  #165 (line in Coconut source)
    def getFeedAuthor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        """
    getFeedAuthor :: FeedGetter Text
    """  #165 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if not _coconut_match_check_3:  #170 (line in Coconut source)
            if _coconut_match_args_len == 1:  #170 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #170 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #170 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_25[0]  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_3 = True  #170 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #170 (line in Coconut source)
                        _coconut_match_check_3 = None  #170 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_24, AtomFeed, 'AtomFeed', 1, ())  #170 (line in Coconut source)
            if _coconut_match_check_3:  #170 (line in Coconut source)
                f = _coconut_match_set_name_f  #170 (line in Coconut source)

                return _coconut_tail_call_of(listToMaybe)([*map(((lambda _coconut_obj: _coconut_obj.personName) if TYPE_CHECKING else _coconut.operator.attrgetter("personName")), f.feedAuthors),])  #170 (line in Coconut source)

        if not _coconut_match_check_3:  #171 (line in Coconut source)
            if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #171 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #171 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #171 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_27[0]  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_3 = True  #171 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #171 (line in Coconut source)
                        _coconut_match_check_3 = None  #171 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_26, RSSFeed, 'RSSFeed', 1, ())  #171 (line in Coconut source)
            if _coconut_match_check_3:  #171 (line in Coconut source)
                f = _coconut_match_set_name_f  #171 (line in Coconut source)

                return f.rssChannel.rssEditor  #171 (line in Coconut source)

        if not _coconut_match_check_3:  #172 (line in Coconut source)
            if _coconut_match_args_len == 1:  #172 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #172 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #172 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_29[0]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_3 = True  #172 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #172 (line in Coconut source)
                        _coconut_match_check_3 = None  #172 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_28, RSS1Feed, 'RSS1Feed', 1, ())  #172 (line in Coconut source)
            if _coconut_match_check_3:  #172 (line in Coconut source)
                f = _coconut_match_set_name_f  #172 (line in Coconut source)

                return _coconut_tail_call_of(_dublin_core)(DC_Creator(), f.feedChannel.channelDC)  #172 (line in Coconut source)

        if not _coconut_match_check_3:  #173 (line in Coconut source)
            if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #173 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #173 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_31[0]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_3 = True  #173 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #173 (line in Coconut source)
                        _coconut_match_check_3 = None  #173 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_30, XMLFeed, 'XMLFeed', 1, ())  #173 (line in Coconut source)
            if _coconut_match_check_3:  #173 (line in Coconut source)
                element = _coconut_match_set_name_element  #173 (line in Coconut source)

                return _coconut_tail_call_of(_in_channel)(  #173 (line in Coconut source)
                    lambda channel: _found_text("managingEditor", channel).__alt__(  #174 (line in Coconut source)
                        _found_text("editor", channel)),  #175 (line in Coconut source)
                    _atom_author,  #177 (line in Coconut source)
                    element)  #178 (line in Coconut source)



        if not _coconut_match_check_3:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getFeedAuthor', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #165 (line in Coconut source)




@_coconut_tco  #182 (line in Coconut source)
def _atom_author(element: Element) -> Maybe[str]:  #182 (line in Coconut source)
    return _coconut_tail_call_of(findChild(atomName("author"), element).__bind__)(_coconut_partial(_child_text, "name"))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atom_author)  #182 (line in Coconut source)


if TYPE_CHECKING:  #187 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    def getFeedTitle(feed: Feed) -> str:  #187 (line in Coconut source)
        """
    getFeedTitle :: Feed -> Text
    -- "" if there's none
    """  #187 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #187 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #187 (line in Coconut source)
                pass  #187 (line in Coconut source)
            else:  #187 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #187 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #193 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #193 (line in Coconut source)
            _coconut_case_f_6 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #193 (line in Coconut source)
            return contentToStr(_coconut_case_f_6.feedTitle)  #193 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #194 (line in Coconut source)
            _coconut_case_f_7 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #194 (line in Coconut source)
            return _coconut_case_f_7.rssChannel.rssTitle  #194 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #195 (line in Coconut source)
            _coconut_case_f_8 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #195 (line in Coconut source)
            return _coconut_case_f_8.feedChannel.channelTitle  #195 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #196 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #196 (line in Coconut source)
            return fromMaybe("", _channel_text("title", "title", element))  #196 (line in Coconut source)


        raise _coconut.NotImplementedError  #187 (line in Coconut source)
else:  #187 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    @_coconut_match_params('1 feed', {"feed": 'Feed', "return": 'str'})  #187 (line in Coconut source)
    def getFeedTitle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #187 (line in Coconut source)
        """
    getFeedTitle :: Feed -> Text
    -- "" if there's none
    """  #187 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #187 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #187 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #187 (line in Coconut source)
        if not _coconut_match_check_4:  #193 (line in Coconut source)
            if _coconut_match_args_len == 1:  #193 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #193 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #193 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #193 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_33[0]  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_4 = True  #193 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #193 (line in Coconut source)
                        _coconut_match_check_4 = None  #193 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_32, AtomFeed, 'AtomFeed', 1, ())  #193 (line in Coconut source)
            if _coconut_match_check_4:  #193 (line in Coconut source)
                f = _coconut_match_set_name_f  #193 (line in Coconut source)

                return _coconut_tail_call_of(contentToStr)(f.feedTitle)  #193 (line in Coconut source)

        if not _coconut_match_check_4:  #194 (line in Coconut source)
            if _coconut_match_args_len == 1:  #194 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #194 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #194 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_35[0]  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_4 = True  #194 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #194 (line in Coconut source)
                        _coconut_match_check_4 = None  #194 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_34, RSSFeed, 'RSSFeed', 1, ())  #194 (line in Coconut source)
            if _coconut_match_check_4:  #194 (line in Coconut source)
                f = _coconut_match_set_name_f  #194 (line in Coconut source)

                return f.rssChannel.rssTitle  #194 (line in Coconut source)

        if not _coconut_match_check_4:  #195 (line in Coconut source)
            if _coconut_match_args_len == 1:  #195 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #195 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #195 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_37[0]  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_4 = True  #195 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #195 (line in Coconut source)
                        _coconut_match_check_4 = None  #195 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_36, RSS1Feed, 'RSS1Feed', 1, ())  #195 (line in Coconut source)
            if _coconut_match_check_4:  #195 (line in Coconut source)
                f = _coconut_match_set_name_f  #195 (line in Coconut source)

                return f.feedChannel.channelTitle  #195 (line in Coconut source)

        if not _coconut_match_check_4:  #196 (line in Coconut source)
            if _coconut_match_args_len == 1:  #196 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #196 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #196 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_39[0]  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_4 = True  #196 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #196 (line in Coconut source)
                        _coconut_match_check_4 = None  #196 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_38, XMLFeed, 'XMLFeed', 1, ())  #196 (line in Coconut source)
            if _coconut_match_check_4:  #196 (line in Coconut source)
                element = _coconut_match_set_name_element  #196 (line in Coconut source)

                return _coconut_tail_call_of(fromMaybe)("", _channel_text("title", "title", element))  #196 (line in Coconut source)



        if not _coconut_match_check_4:  #187 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getFeedTitle', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #187 (line in Coconut source)




if TYPE_CHECKING:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    def getFeedHome(feed: Feed) -> Maybe[str]:  #199 (line in Coconut source)
        """
    getFeedHome :: FeedGetter URLString
    -- where the feed itself is, as far as it says
    """  #199 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #199 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #199 (line in Coconut source)
                pass  #199 (line in Coconut source)
            else:  #199 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #199 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #207 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #205 (line in Coconut source)
            _coconut_case_f_9 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #205 (line in Coconut source)
            return _links("self", _coconut_case_f_9.feedLinks).__fmap__(((lambda _coconut_obj: _coconut_obj.linkHref) if TYPE_CHECKING else _coconut.operator.attrgetter("linkHref")))  #205 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #206 (line in Coconut source)
            _coconut_case_f_10 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #206 (line in Coconut source)
            return Just(_coconut_case_f_10.rssChannel.rssLink)  #206 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #207 (line in Coconut source)
            _coconut_case_f_11 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #207 (line in Coconut source)
            return Just(_coconut_case_f_11.feedChannel.channelURI)  #207 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #210 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(  #208 (line in Coconut source)
                feed))[0]  #210 (line in Coconut source)
            return _in_channel(  #208 (line in Coconut source)
                _coconut_partial(_found_text, "link"),  #209 (line in Coconut source)
                lambda feed: findChild(atomName("link"), feed).__bind__(_coconut_partial(attributeText, "href")),  #210 (line in Coconut source)
                element)  #211 (line in Coconut source)


        raise _coconut.NotImplementedError  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    @_coconut_match_params('1 feed', {"feed": 'Feed', "return": 'Maybe[str]'})  #199 (line in Coconut source)
    def getFeedHome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)
        """
    getFeedHome :: FeedGetter URLString
    -- where the feed itself is, as far as it says
    """  #199 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
        if not _coconut_match_check_5:  #205 (line in Coconut source)
            if _coconut_match_args_len == 1:  #205 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #205 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #205 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #205 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_41[0]  #205 (line in Coconut source)
                        if not _coconut_match_kwargs:  #205 (line in Coconut source)
                            _coconut_match_check_5 = True  #205 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #205 (line in Coconut source)
                        _coconut_match_check_5 = None  #205 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_40, AtomFeed, 'AtomFeed', 1, ())  #205 (line in Coconut source)
            if _coconut_match_check_5:  #205 (line in Coconut source)
                f = _coconut_match_set_name_f  #205 (line in Coconut source)

                return _coconut_tail_call_of(_links("self", f.feedLinks).__fmap__)(((lambda _coconut_obj: _coconut_obj.linkHref) if TYPE_CHECKING else _coconut.operator.attrgetter("linkHref")))  #205 (line in Coconut source)

        if not _coconut_match_check_5:  #206 (line in Coconut source)
            if _coconut_match_args_len == 1:  #206 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #206 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #206 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #206 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_43[0]  #206 (line in Coconut source)
                        if not _coconut_match_kwargs:  #206 (line in Coconut source)
                            _coconut_match_check_5 = True  #206 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #206 (line in Coconut source)
                        _coconut_match_check_5 = None  #206 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_42, RSSFeed, 'RSSFeed', 1, ())  #206 (line in Coconut source)
            if _coconut_match_check_5:  #206 (line in Coconut source)
                f = _coconut_match_set_name_f  #206 (line in Coconut source)

                return _coconut_tail_call_of(Just)(f.rssChannel.rssLink)  #206 (line in Coconut source)

        if not _coconut_match_check_5:  #207 (line in Coconut source)
            if _coconut_match_args_len == 1:  #207 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #207 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #207 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #207 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #207 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_45[0]  #207 (line in Coconut source)
                        if not _coconut_match_kwargs:  #207 (line in Coconut source)
                            _coconut_match_check_5 = True  #207 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #207 (line in Coconut source)
                        _coconut_match_check_5 = None  #207 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_44, RSS1Feed, 'RSS1Feed', 1, ())  #207 (line in Coconut source)
            if _coconut_match_check_5:  #207 (line in Coconut source)
                f = _coconut_match_set_name_f  #207 (line in Coconut source)

                return _coconut_tail_call_of(Just)(f.feedChannel.channelURI)  #207 (line in Coconut source)

        if not _coconut_match_check_5:  #208 (line in Coconut source)
            if _coconut_match_args_len == 1:  #208 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #208 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #208 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_47[0]  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_5 = True  #208 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #208 (line in Coconut source)
                        _coconut_match_check_5 = None  #208 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_46, XMLFeed, 'XMLFeed', 1, ())  #208 (line in Coconut source)
            if _coconut_match_check_5:  #208 (line in Coconut source)
                element = _coconut_match_set_name_element  #208 (line in Coconut source)

                return _coconut_tail_call_of(_in_channel)(_coconut_partial(  #208 (line in Coconut source)
                    _found_text, "link"),  #209 (line in Coconut source)
                    lambda feed: findChild(atomName("link"), feed).__bind__(_coconut_partial(attributeText, "href")),  #210 (line in Coconut source)
                    element)  #211 (line in Coconut source)



        if not _coconut_match_check_5:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getFeedHome', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #199 (line in Coconut source)




if TYPE_CHECKING:  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    def getFeedHTML(feed: Feed) -> Maybe[str]:  #215 (line in Coconut source)
        """
    getFeedHTML :: FeedGetter URLString
    -- the page that the feed is about
    """  #215 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #215 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #215 (line in Coconut source)
                pass  #215 (line in Coconut source)
            else:  #215 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #215 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #222 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #221 (line in Coconut source)
            _coconut_case_f_12 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #221 (line in Coconut source)
            return _html_link(_coconut_case_f_12.feedLinks)  #221 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #222 (line in Coconut source)
            _coconut_case_f_13 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #222 (line in Coconut source)
            return Just(_coconut_case_f_13.rssChannel.rssLink)  #222 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #223 (line in Coconut source)
            _coconut_case_f_14 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #223 (line in Coconut source)
            return Just(_coconut_case_f_14.feedChannel.channelLink)  #223 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #224 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #224 (line in Coconut source)
            return findElement("channel", element).__bind__(  #224 (line in Coconut source)
                _coconut_partial(_found_text, "link"))  #225 (line in Coconut source)


        raise _coconut.NotImplementedError  #215 (line in Coconut source)
else:  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    @_coconut_match_params('1 feed', {"feed": 'Feed', "return": 'Maybe[str]'})  #215 (line in Coconut source)
    def getFeedHTML(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #215 (line in Coconut source)
        """
    getFeedHTML :: FeedGetter URLString
    -- the page that the feed is about
    """  #215 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #215 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #215 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #215 (line in Coconut source)
        if not _coconut_match_check_6:  #221 (line in Coconut source)
            if _coconut_match_args_len == 1:  #221 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #221 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #221 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #221 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_49[0]  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_6 = True  #221 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_49 is None:  #221 (line in Coconut source)
                        _coconut_match_check_6 = None  #221 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_48, AtomFeed, 'AtomFeed', 1, ())  #221 (line in Coconut source)
            if _coconut_match_check_6:  #221 (line in Coconut source)
                f = _coconut_match_set_name_f  #221 (line in Coconut source)

                return _coconut_tail_call_of(_html_link)(f.feedLinks)  #221 (line in Coconut source)

        if not _coconut_match_check_6:  #222 (line in Coconut source)
            if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #222 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #222 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #222 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #222 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_51[0]  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_6 = True  #222 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #222 (line in Coconut source)
                        _coconut_match_check_6 = None  #222 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_50, RSSFeed, 'RSSFeed', 1, ())  #222 (line in Coconut source)
            if _coconut_match_check_6:  #222 (line in Coconut source)
                f = _coconut_match_set_name_f  #222 (line in Coconut source)

                return _coconut_tail_call_of(Just)(f.rssChannel.rssLink)  #222 (line in Coconut source)

        if not _coconut_match_check_6:  #223 (line in Coconut source)
            if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #223 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #223 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_53[0]  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_6 = True  #223 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #223 (line in Coconut source)
                        _coconut_match_check_6 = None  #223 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_52, RSS1Feed, 'RSS1Feed', 1, ())  #223 (line in Coconut source)
            if _coconut_match_check_6:  #223 (line in Coconut source)
                f = _coconut_match_set_name_f  #223 (line in Coconut source)

                return _coconut_tail_call_of(Just)(f.feedChannel.channelLink)  #223 (line in Coconut source)

        if not _coconut_match_check_6:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #224 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_55[0]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_6 = True  #224 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #224 (line in Coconut source)
                        _coconut_match_check_6 = None  #224 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_54, XMLFeed, 'XMLFeed', 1, ())  #224 (line in Coconut source)
            if _coconut_match_check_6:  #224 (line in Coconut source)
                element = _coconut_match_set_name_element  #224 (line in Coconut source)

                return _coconut_tail_call_of(findElement("channel", element).__bind__)(_coconut_partial(  #224 (line in Coconut source)
                    _found_text, "link"))  #225 (line in Coconut source)



        if not _coconut_match_check_6:  #215 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getFeedHTML', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #215 (line in Coconut source)




if TYPE_CHECKING:  #229 (line in Coconut source)
    @_coconut_tco  #229 (line in Coconut source)
    def getFeedDescription(feed: Feed) -> Maybe[str]:  #229 (line in Coconut source)
        """
    getFeedDescription :: FeedGetter Text
    """  #229 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #229 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #229 (line in Coconut source)
                pass  #229 (line in Coconut source)
            else:  #229 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #229 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #235 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #236 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #237 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #234 (line in Coconut source)
            _coconut_case_f_15 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #234 (line in Coconut source)
            return _coconut_case_f_15.feedSubtitle.__fmap__(contentToStr)  #234 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #235 (line in Coconut source)
            _coconut_case_f_16 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #235 (line in Coconut source)
            return Just(_coconut_case_f_16.rssChannel.rssDescription)  #235 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #236 (line in Coconut source)
            _coconut_case_f_17 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #236 (line in Coconut source)
            return Just(_coconut_case_f_17.feedChannel.channelDesc)  #236 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #237 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #237 (line in Coconut source)
            return _channel_text("description", "subtitle", element)  #237 (line in Coconut source)


        raise _coconut.NotImplementedError  #229 (line in Coconut source)
else:  #229 (line in Coconut source)
    @_coconut_tco  #229 (line in Coconut source)
    @_coconut_match_params('1 feed', {"feed": 'Feed', "return": 'Maybe[str]'})  #229 (line in Coconut source)
    def getFeedDescription(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #229 (line in Coconut source)
        """
    getFeedDescription :: FeedGetter Text
    """  #229 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #229 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #229 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #229 (line in Coconut source)
        if not _coconut_match_check_7:  #234 (line in Coconut source)
            if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #234 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #234 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_57[0]  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_7 = True  #234 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #234 (line in Coconut source)
                        _coconut_match_check_7 = None  #234 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_56, AtomFeed, 'AtomFeed', 1, ())  #234 (line in Coconut source)
            if _coconut_match_check_7:  #234 (line in Coconut source)
                f = _coconut_match_set_name_f  #234 (line in Coconut source)

                return _coconut_tail_call_of(f.feedSubtitle.__fmap__)(contentToStr)  #234 (line in Coconut source)

        if not _coconut_match_check_7:  #235 (line in Coconut source)
            if _coconut_match_args_len == 1:  #235 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0]  #235 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #235 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #235 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_59[0]  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_7 = True  #235 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #235 (line in Coconut source)
                        _coconut_match_check_7 = None  #235 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_58, RSSFeed, 'RSSFeed', 1, ())  #235 (line in Coconut source)
            if _coconut_match_check_7:  #235 (line in Coconut source)
                f = _coconut_match_set_name_f  #235 (line in Coconut source)

                return _coconut_tail_call_of(Just)(f.rssChannel.rssDescription)  #235 (line in Coconut source)

        if not _coconut_match_check_7:  #236 (line in Coconut source)
            if _coconut_match_args_len == 1:  #236 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #236 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #236 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #236 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #236 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_61[0]  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_7 = True  #236 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #236 (line in Coconut source)
                        _coconut_match_check_7 = None  #236 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_60, RSS1Feed, 'RSS1Feed', 1, ())  #236 (line in Coconut source)
            if _coconut_match_check_7:  #236 (line in Coconut source)
                f = _coconut_match_set_name_f  #236 (line in Coconut source)

                return _coconut_tail_call_of(Just)(f.feedChannel.channelDesc)  #236 (line in Coconut source)

        if not _coconut_match_check_7:  #237 (line in Coconut source)
            if _coconut_match_args_len == 1:  #237 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[0]  #237 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #237 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #237 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #237 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_63[0]  #237 (line in Coconut source)
                        if not _coconut_match_kwargs:  #237 (line in Coconut source)
                            _coconut_match_check_7 = True  #237 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_63 is None:  #237 (line in Coconut source)
                        _coconut_match_check_7 = None  #237 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_62, XMLFeed, 'XMLFeed', 1, ())  #237 (line in Coconut source)
            if _coconut_match_check_7:  #237 (line in Coconut source)
                element = _coconut_match_set_name_element  #237 (line in Coconut source)

                return _coconut_tail_call_of(_channel_text)("description", "subtitle", element)  #237 (line in Coconut source)



        if not _coconut_match_check_7:  #229 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getFeedDescription', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_7)  #229 (line in Coconut source)




if TYPE_CHECKING:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    def getFeedPubDate(feed: Feed) -> Maybe[str]:  #240 (line in Coconut source)
        """
    getFeedPubDate :: FeedGetter DateString
    """  #240 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_8() -> None:  #240 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #240 (line in Coconut source)
                pass  #240 (line in Coconut source)
            else:  #240 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #240 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        _coconut_case_fields_34 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
        _coconut_case_fields_35 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #248 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #245 (line in Coconut source)
            _coconut_case_f_18 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #245 (line in Coconut source)
            return Just(_coconut_case_f_18.feedUpdated)  #245 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #246 (line in Coconut source)
            _coconut_case_f_19 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #246 (line in Coconut source)
            return _coconut_case_f_19.rssChannel.rssPubDate  #246 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #247 (line in Coconut source)
            _coconut_case_f_20 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #247 (line in Coconut source)
            return _dublin_core(DC_Date(), _coconut_case_f_20.feedChannel.channelDC)  #247 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #248 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #248 (line in Coconut source)
            return _channel_text("pubDate", "published", element)  #248 (line in Coconut source)


        raise _coconut.NotImplementedError  #240 (line in Coconut source)
else:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    @_coconut_match_params('1 feed', {"feed": 'Feed', "return": 'Maybe[str]'})  #240 (line in Coconut source)
    def getFeedPubDate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #240 (line in Coconut source)
        """
    getFeedPubDate :: FeedGetter DateString
    """  #240 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #240 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #240 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #240 (line in Coconut source)
        if not _coconut_match_check_8:  #245 (line in Coconut source)
            if _coconut_match_args_len == 1:  #245 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #245 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #245 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #245 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_65[0]  #245 (line in Coconut source)
                        if not _coconut_match_kwargs:  #245 (line in Coconut source)
                            _coconut_match_check_8 = True  #245 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_65 is None:  #245 (line in Coconut source)
                        _coconut_match_check_8 = None  #245 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_64, AtomFeed, 'AtomFeed', 1, ())  #245 (line in Coconut source)
            if _coconut_match_check_8:  #245 (line in Coconut source)
                f = _coconut_match_set_name_f  #245 (line in Coconut source)

                return _coconut_tail_call_of(Just)(f.feedUpdated)  #245 (line in Coconut source)

        if not _coconut_match_check_8:  #246 (line in Coconut source)
            if _coconut_match_args_len == 1:  #246 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #246 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #246 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_67[0]  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_8 = True  #246 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_67 is None:  #246 (line in Coconut source)
                        _coconut_match_check_8 = None  #246 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_66, RSSFeed, 'RSSFeed', 1, ())  #246 (line in Coconut source)
            if _coconut_match_check_8:  #246 (line in Coconut source)
                f = _coconut_match_set_name_f  #246 (line in Coconut source)

                return f.rssChannel.rssPubDate  #246 (line in Coconut source)

        if not _coconut_match_check_8:  #247 (line in Coconut source)
            if _coconut_match_args_len == 1:  #247 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0]  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #247 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #247 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #247 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_69[0]  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_8 = True  #247 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_69 is None:  #247 (line in Coconut source)
                        _coconut_match_check_8 = None  #247 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_68, RSS1Feed, 'RSS1Feed', 1, ())  #247 (line in Coconut source)
            if _coconut_match_check_8:  #247 (line in Coconut source)
                f = _coconut_match_set_name_f  #247 (line in Coconut source)

                return _coconut_tail_call_of(_dublin_core)(DC_Date(), f.feedChannel.channelDC)  #247 (line in Coconut source)

        if not _coconut_match_check_8:  #248 (line in Coconut source)
            if _coconut_match_args_len == 1:  #248 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0]  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #248 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #248 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #248 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_71[0]  #248 (line in Coconut source)
                        if not _coconut_match_kwargs:  #248 (line in Coconut source)
                            _coconut_match_check_8 = True  #248 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_71 is None:  #248 (line in Coconut source)
                        _coconut_match_check_8 = None  #248 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_70, XMLFeed, 'XMLFeed', 1, ())  #248 (line in Coconut source)
            if _coconut_match_check_8:  #248 (line in Coconut source)
                element = _coconut_match_set_name_element  #248 (line in Coconut source)

                return _coconut_tail_call_of(_channel_text)("pubDate", "published", element)  #248 (line in Coconut source)



        if not _coconut_match_check_8:  #240 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getFeedPubDate', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_8)  #240 (line in Coconut source)




if TYPE_CHECKING:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    def getFeedLastUpdate(feed: Feed) -> Maybe[str]:  #251 (line in Coconut source)
        """
    getFeedLastUpdate :: FeedGetter Text
    """  #251 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_9() -> None:  #251 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #251 (line in Coconut source)
                pass  #251 (line in Coconut source)
            else:  #251 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #251 (line in Coconut source)
        _coconut_case_fields_36 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
        _coconut_case_fields_37 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        _coconut_case_fields_38 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        _coconut_case_fields_39 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #256 (line in Coconut source)
            _coconut_case_f_21 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #256 (line in Coconut source)
            return Just(_coconut_case_f_21.feedUpdated)  #256 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #257 (line in Coconut source)
            _coconut_case_f_22 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #257 (line in Coconut source)
            return _coconut_case_f_22.rssChannel.rssLastUpdate.__alt__(_coconut_case_f_22.rssChannel.rssPubDate)  #257 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #258 (line in Coconut source)
            _coconut_case_f_23 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #258 (line in Coconut source)
            return _dublin_core(DC_Date(), _coconut_case_f_23.feedChannel.channelDC)  #258 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #259 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #259 (line in Coconut source)
            return _channel_text("lastBuildDate", "updated", element).__alt__(  #259 (line in Coconut source)
                _channel_text("pubDate", "updated", element))  #260 (line in Coconut source)


        #: getFeedDate :: FeedGetter DateString
        raise _coconut.NotImplementedError  #251 (line in Coconut source)
else:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    @_coconut_match_params('1 feed', {"feed": 'Feed', "return": 'Maybe[str]'})  #251 (line in Coconut source)
    def getFeedLastUpdate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)
        """
    getFeedLastUpdate :: FeedGetter Text
    """  #251 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #251 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
        if not _coconut_match_check_9:  #256 (line in Coconut source)
            if _coconut_match_args_len == 1:  #256 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #256 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #256 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #256 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_73[0]  #256 (line in Coconut source)
                        if not _coconut_match_kwargs:  #256 (line in Coconut source)
                            _coconut_match_check_9 = True  #256 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_73 is None:  #256 (line in Coconut source)
                        _coconut_match_check_9 = None  #256 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_72, AtomFeed, 'AtomFeed', 1, ())  #256 (line in Coconut source)
            if _coconut_match_check_9:  #256 (line in Coconut source)
                f = _coconut_match_set_name_f  #256 (line in Coconut source)

                return _coconut_tail_call_of(Just)(f.feedUpdated)  #256 (line in Coconut source)

        if not _coconut_match_check_9:  #257 (line in Coconut source)
            if _coconut_match_args_len == 1:  #257 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0]  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #257 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_74, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #257 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_75[0]  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_9 = True  #257 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_75 is None:  #257 (line in Coconut source)
                        _coconut_match_check_9 = None  #257 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_74, RSSFeed, 'RSSFeed', 1, ())  #257 (line in Coconut source)
            if _coconut_match_check_9:  #257 (line in Coconut source)
                f = _coconut_match_set_name_f  #257 (line in Coconut source)

                return _coconut_tail_call_of(f.rssChannel.rssLastUpdate.__alt__)(f.rssChannel.rssPubDate)  #257 (line in Coconut source)

        if not _coconut_match_check_9:  #258 (line in Coconut source)
            if _coconut_match_args_len == 1:  #258 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[0]  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #258 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #258 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_77[0]  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_9 = True  #258 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_77 is None:  #258 (line in Coconut source)
                        _coconut_match_check_9 = None  #258 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_76, RSS1Feed, 'RSS1Feed', 1, ())  #258 (line in Coconut source)
            if _coconut_match_check_9:  #258 (line in Coconut source)
                f = _coconut_match_set_name_f  #258 (line in Coconut source)

                return _coconut_tail_call_of(_dublin_core)(DC_Date(), f.feedChannel.channelDC)  #258 (line in Coconut source)

        if not _coconut_match_check_9:  #259 (line in Coconut source)
            if _coconut_match_args_len == 1:  #259 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0]  #259 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #259 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_78, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #259 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_79[0]  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_9 = True  #259 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_79 is None:  #259 (line in Coconut source)
                        _coconut_match_check_9 = None  #259 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_78, XMLFeed, 'XMLFeed', 1, ())  #259 (line in Coconut source)
            if _coconut_match_check_9:  #259 (line in Coconut source)
                element = _coconut_match_set_name_element  #259 (line in Coconut source)

                return _coconut_tail_call_of(_channel_text("lastBuildDate", "updated", element).__alt__)(  #259 (line in Coconut source)
                    _channel_text("pubDate", "updated", element))  #260 (line in Coconut source)




        if not _coconut_match_check_9:  #251 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getFeedLastUpdate', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_9)  #251 (line in Coconut source)




getFeedDate: _coconut.typing.Callable[[Feed], Maybe[str]] = getFeedPubDate  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)


if TYPE_CHECKING:  #268 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    def getFeedLogoLink(feed: Feed) -> Maybe[str]:  #268 (line in Coconut source)
        """
    getFeedLogoLink :: FeedGetter URLString
    """  #268 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_10() -> None:  #268 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #268 (line in Coconut source)
                pass  #268 (line in Coconut source)
            else:  #268 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #268 (line in Coconut source)
        _coconut_case_fields_40 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #273 (line in Coconut source)
        _coconut_case_fields_41 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
        _coconut_case_fields_42 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #275 (line in Coconut source)
        _coconut_case_fields_43 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #273 (line in Coconut source)
            _coconut_case_f_24 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #273 (line in Coconut source)
            return _coconut_case_f_24.feedLogo  #273 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #274 (line in Coconut source)
            _coconut_case_f_25 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #274 (line in Coconut source)
            return _coconut_case_f_25.rssChannel.rssImage.__fmap__(((lambda _coconut_obj: _coconut_obj.rssImageURL) if TYPE_CHECKING else _coconut.operator.attrgetter("rssImageURL")))  #274 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #275 (line in Coconut source)
            _coconut_case_f_26 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #275 (line in Coconut source)
            return _coconut_case_f_26.feedImage.__fmap__(((lambda _coconut_obj: _coconut_obj.imageURL) if TYPE_CHECKING else _coconut.operator.attrgetter("imageURL")))  #275 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #276 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #276 (line in Coconut source)
            return _in_channel(  #276 (line in Coconut source)
                lambda channel: findElement("image", channel).__bind__(_coconut_partial(_found_text, "url")),  #277 (line in Coconut source)
                _coconut_partial(_child_text, "logo"),  #278 (line in Coconut source)
                element)  #279 (line in Coconut source)


        raise _coconut.NotImplementedError  #268 (line in Coconut source)
else:  #268 (line in Coconut source)
    @_coconut_tco  #268 (line in Coconut source)
    @_coconut_match_params('1 feed', {"feed": 'Feed', "return": 'Maybe[str]'})  #268 (line in Coconut source)
    def getFeedLogoLink(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #268 (line in Coconut source)
        """
    getFeedLogoLink :: FeedGetter URLString
    """  #268 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #268 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #268 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #268 (line in Coconut source)
        if not _coconut_match_check_10:  #273 (line in Coconut source)
            if _coconut_match_args_len == 1:  #273 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0]  #273 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_80, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #273 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_80, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #273 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #273 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_81[0]  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_10 = True  #273 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_81 is None:  #273 (line in Coconut source)
                        _coconut_match_check_10 = None  #273 (line in Coconut source)
                        _coconut_match_left_out_10 = (_coconut_match_temp_80, AtomFeed, 'AtomFeed', 1, ())  #273 (line in Coconut source)
            if _coconut_match_check_10:  #273 (line in Coconut source)
                f = _coconut_match_set_name_f  #273 (line in Coconut source)

                return f.feedLogo  #273 (line in Coconut source)

        if not _coconut_match_check_10:  #274 (line in Coconut source)
            if _coconut_match_args_len == 1:  #274 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0]  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_82, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #274 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_fields(_coconut_match_temp_82, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                    if _coconut_match_temp_83 is not None:  #274 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_83[0]  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_10 = True  #274 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_83 is None:  #274 (line in Coconut source)
                        _coconut_match_check_10 = None  #274 (line in Coconut source)
                        _coconut_match_left_out_10 = (_coconut_match_temp_82, RSSFeed, 'RSSFeed', 1, ())  #274 (line in Coconut source)
            if _coconut_match_check_10:  #274 (line in Coconut source)
                f = _coconut_match_set_name_f  #274 (line in Coconut source)

                return _coconut_tail_call_of(f.rssChannel.rssImage.__fmap__)(((lambda _coconut_obj: _coconut_obj.rssImageURL) if TYPE_CHECKING else _coconut.operator.attrgetter("rssImageURL")))  #274 (line in Coconut source)

        if not _coconut_match_check_10:  #275 (line in Coconut source)
            if _coconut_match_args_len == 1:  #275 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[0]  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_84, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #275 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_fields(_coconut_match_temp_84, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #275 (line in Coconut source)
                    if _coconut_match_temp_85 is not None:  #275 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_85[0]  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_10 = True  #275 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_85 is None:  #275 (line in Coconut source)
                        _coconut_match_check_10 = None  #275 (line in Coconut source)
                        _coconut_match_left_out_10 = (_coconut_match_temp_84, RSS1Feed, 'RSS1Feed', 1, ())  #275 (line in Coconut source)
            if _coconut_match_check_10:  #275 (line in Coconut source)
                f = _coconut_match_set_name_f  #275 (line in Coconut source)

                return _coconut_tail_call_of(f.feedImage.__fmap__)(((lambda _coconut_obj: _coconut_obj.imageURL) if TYPE_CHECKING else _coconut.operator.attrgetter("imageURL")))  #275 (line in Coconut source)

        if not _coconut_match_check_10:  #276 (line in Coconut source)
            if _coconut_match_args_len == 1:  #276 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[0]  #276 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #276 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_fields(_coconut_match_temp_86, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #276 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_87[0]  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_10 = True  #276 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_87 is None:  #276 (line in Coconut source)
                        _coconut_match_check_10 = None  #276 (line in Coconut source)
                        _coconut_match_left_out_10 = (_coconut_match_temp_86, XMLFeed, 'XMLFeed', 1, ())  #276 (line in Coconut source)
            if _coconut_match_check_10:  #276 (line in Coconut source)
                element = _coconut_match_set_name_element  #276 (line in Coconut source)

                return _coconut_tail_call_of(_in_channel)(  #276 (line in Coconut source)
                    lambda channel: findElement("image", channel).__bind__(_coconut_partial(_found_text, "url")),  #277 (line in Coconut source)
                    _coconut_partial(_child_text, "logo"),  #278 (line in Coconut source)
                    element)  #279 (line in Coconut source)



        if not _coconut_match_check_10:  #268 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getFeedLogoLink', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_10 is None and _coconut_match_left_out_10)  #268 (line in Coconut source)




if TYPE_CHECKING:  #283 (line in Coconut source)
    @_coconut_tco  #283 (line in Coconut source)
    def getFeedLanguage(feed: Feed) -> Maybe[str]:  #283 (line in Coconut source)
        """
    getFeedLanguage :: FeedGetter Text
    """  #283 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_11() -> None:  #283 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #283 (line in Coconut source)
                pass  #283 (line in Coconut source)
            else:  #283 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #283 (line in Coconut source)
        _coconut_case_fields_44 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #288 (line in Coconut source)
        _coconut_case_fields_45 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #289 (line in Coconut source)
        _coconut_case_fields_46 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #290 (line in Coconut source)
        _coconut_case_fields_47 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #291 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #288 (line in Coconut source)
            _coconut_case_f_27 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #288 (line in Coconut source)
            return _language(Element(atomName("feed"), _coconut_case_f_27.feedAttrs))  #288 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #289 (line in Coconut source)
            _coconut_case_f_28 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #289 (line in Coconut source)
            return _coconut_case_f_28.rssChannel.rssLanguage  #289 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #290 (line in Coconut source)
            _coconut_case_f_29 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #290 (line in Coconut source)
            return _dublin_core(DC_Language(), _coconut_case_f_29.feedChannel.channelDC)  #290 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #291 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #291 (line in Coconut source)
            return _in_channel(_coconut_partial(_found_text, "language"), _language, element)  #291 (line in Coconut source)


        raise _coconut.NotImplementedError  #283 (line in Coconut source)
else:  #283 (line in Coconut source)
    @_coconut_tco  #283 (line in Coconut source)
    @_coconut_match_params('1 feed', {"feed": 'Feed', "return": 'Maybe[str]'})  #283 (line in Coconut source)
    def getFeedLanguage(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #283 (line in Coconut source)
        """
    getFeedLanguage :: FeedGetter Text
    """  #283 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #283 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #283 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #283 (line in Coconut source)
        if not _coconut_match_check_11:  #288 (line in Coconut source)
            if _coconut_match_args_len == 1:  #288 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0]  #288 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_88, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #288 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_fields(_coconut_match_temp_88, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #288 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #288 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_89[0]  #288 (line in Coconut source)
                        if not _coconut_match_kwargs:  #288 (line in Coconut source)
                            _coconut_match_check_11 = True  #288 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_89 is None:  #288 (line in Coconut source)
                        _coconut_match_check_11 = None  #288 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_88, AtomFeed, 'AtomFeed', 1, ())  #288 (line in Coconut source)
            if _coconut_match_check_11:  #288 (line in Coconut source)
                f = _coconut_match_set_name_f  #288 (line in Coconut source)

                return _coconut_tail_call_of(_language)(Element(atomName("feed"), f.feedAttrs))  #288 (line in Coconut source)

        if not _coconut_match_check_11:  #289 (line in Coconut source)
            if _coconut_match_args_len == 1:  #289 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0]  #289 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_90, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #289 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_fields(_coconut_match_temp_90, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #289 (line in Coconut source)
                    if _coconut_match_temp_91 is not None:  #289 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_91[0]  #289 (line in Coconut source)
                        if not _coconut_match_kwargs:  #289 (line in Coconut source)
                            _coconut_match_check_11 = True  #289 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_91 is None:  #289 (line in Coconut source)
                        _coconut_match_check_11 = None  #289 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_90, RSSFeed, 'RSSFeed', 1, ())  #289 (line in Coconut source)
            if _coconut_match_check_11:  #289 (line in Coconut source)
                f = _coconut_match_set_name_f  #289 (line in Coconut source)

                return f.rssChannel.rssLanguage  #289 (line in Coconut source)

        if not _coconut_match_check_11:  #290 (line in Coconut source)
            if _coconut_match_args_len == 1:  #290 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[0]  #290 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_92, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #290 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_fields(_coconut_match_temp_92, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #290 (line in Coconut source)
                    if _coconut_match_temp_93 is not None:  #290 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_93[0]  #290 (line in Coconut source)
                        if not _coconut_match_kwargs:  #290 (line in Coconut source)
                            _coconut_match_check_11 = True  #290 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_93 is None:  #290 (line in Coconut source)
                        _coconut_match_check_11 = None  #290 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_92, RSS1Feed, 'RSS1Feed', 1, ())  #290 (line in Coconut source)
            if _coconut_match_check_11:  #290 (line in Coconut source)
                f = _coconut_match_set_name_f  #290 (line in Coconut source)

                return _coconut_tail_call_of(_dublin_core)(DC_Language(), f.feedChannel.channelDC)  #290 (line in Coconut source)

        if not _coconut_match_check_11:  #291 (line in Coconut source)
            if _coconut_match_args_len == 1:  #291 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[0]  #291 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_94, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #291 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_fields(_coconut_match_temp_94, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #291 (line in Coconut source)
                    if _coconut_match_temp_95 is not None:  #291 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_95[0]  #291 (line in Coconut source)
                        if not _coconut_match_kwargs:  #291 (line in Coconut source)
                            _coconut_match_check_11 = True  #291 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_95 is None:  #291 (line in Coconut source)
                        _coconut_match_check_11 = None  #291 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_94, XMLFeed, 'XMLFeed', 1, ())  #291 (line in Coconut source)
            if _coconut_match_check_11:  #291 (line in Coconut source)
                element = _coconut_match_set_name_element  #291 (line in Coconut source)

                return _coconut_tail_call_of(_in_channel)(_coconut_partial(_found_text, "language"), _language, element)  #291 (line in Coconut source)



        if not _coconut_match_check_11:  #283 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getFeedLanguage', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_11 is None and _coconut_match_left_out_11)  #283 (line in Coconut source)




@_coconut_tco  #294 (line in Coconut source)
def _language(element: Element) -> Maybe[str]:  #294 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)([  #294 (line in Coconut source)
        fromMaybe("", attributeText(name, element))  #295 (line in Coconut source)
        for name, _ in element.elementAttributes if name.nameLocalName == "lang"])  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_language)  #294 (line in Coconut source)


if TYPE_CHECKING:  #300 (line in Coconut source)
    def getFeedCategories(feed: Feed) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Maybe[str]])]:  #300 (line in Coconut source)
        """
    getFeedCategories :: Feed -> [(Text, Maybe Text)]
    -- each with what it's a category of, if it says
    """  #300 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_12() -> None:  #300 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #300 (line in Coconut source)
                pass  #300 (line in Coconut source)
            else:  #300 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #300 (line in Coconut source)
        _coconut_case_fields_48 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        _coconut_case_fields_49 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
        _coconut_case_fields_50 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #310 (line in Coconut source)
        _coconut_case_fields_51 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #314 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #306 (line in Coconut source)
            _coconut_case_f_30 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #306 (line in Coconut source)
            return [(c.catTerm, c.catScheme) for c in _coconut_case_f_30.feedCategories]  #306 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #307 (line in Coconut source)
            _coconut_case_f_31 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #307 (line in Coconut source)
            return [(c.rssCategoryValue, c.rssCategoryDomain) for c in _coconut_case_f_31.rssChannel.rssCategories]  #308 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #310 (line in Coconut source)
            _coconut_case_f_32 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #310 (line in Coconut source)
            return [(item.dcText, nothing) for item in _coconut_case_f_32.feedChannel.channelDC  #311 (line in Coconut source)
                if item.dcElt == DC_Subject()]  #312 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #314 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #314 (line in Coconut source)
            return [(allText(category), attributeText("domain", category))  #315 (line in Coconut source)
                for channel in findElements("channel", element)  #316 (line in Coconut source)
                for category in findElements("category", channel)]  #317 (line in Coconut source)


        raise _coconut.NotImplementedError  #300 (line in Coconut source)
else:  #300 (line in Coconut source)
    @_coconut_match_params('1 feed', {"feed": 'Feed', "return": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, Maybe[str]])]'})  #300 (line in Coconut source)
    def getFeedCategories(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #300 (line in Coconut source)
        """
    getFeedCategories :: Feed -> [(Text, Maybe Text)]
    -- each with what it's a category of, if it says
    """  #300 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #300 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #300 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #300 (line in Coconut source)
        if not _coconut_match_check_12:  #306 (line in Coconut source)
            if _coconut_match_args_len == 1:  #306 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[0]  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #306 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_fields(_coconut_match_temp_96, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                    if _coconut_match_temp_97 is not None:  #306 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_97[0]  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_12 = True  #306 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_97 is None:  #306 (line in Coconut source)
                        _coconut_match_check_12 = None  #306 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_96, AtomFeed, 'AtomFeed', 1, ())  #306 (line in Coconut source)
            if _coconut_match_check_12:  #306 (line in Coconut source)
                f = _coconut_match_set_name_f  #306 (line in Coconut source)

                return [(c.catTerm, c.catScheme) for c in f.feedCategories]  #306 (line in Coconut source)

        if not _coconut_match_check_12:  #307 (line in Coconut source)
            if _coconut_match_args_len == 1:  #307 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0]  #307 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_98, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #307 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_fields(_coconut_match_temp_98, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
                    if _coconut_match_temp_99 is not None:  #307 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_99[0]  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_12 = True  #307 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_99 is None:  #307 (line in Coconut source)
                        _coconut_match_check_12 = None  #307 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_98, RSSFeed, 'RSSFeed', 1, ())  #307 (line in Coconut source)
            if _coconut_match_check_12:  #307 (line in Coconut source)
                f = _coconut_match_set_name_f  #307 (line in Coconut source)

                return [(c.rssCategoryValue, c.rssCategoryDomain) for c in f.rssChannel.rssCategories]  #308 (line in Coconut source)

        if not _coconut_match_check_12:  #310 (line in Coconut source)
            if _coconut_match_args_len == 1:  #310 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[0]  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_100, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #310 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_fields(_coconut_match_temp_100, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #310 (line in Coconut source)
                    if _coconut_match_temp_101 is not None:  #310 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_101[0]  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_12 = True  #310 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_101 is None:  #310 (line in Coconut source)
                        _coconut_match_check_12 = None  #310 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_100, RSS1Feed, 'RSS1Feed', 1, ())  #310 (line in Coconut source)
            if _coconut_match_check_12:  #310 (line in Coconut source)
                f = _coconut_match_set_name_f  #310 (line in Coconut source)

                return [(item.dcText, nothing) for item in f.feedChannel.channelDC  #311 (line in Coconut source)
                    if item.dcElt == DC_Subject()]  #312 (line in Coconut source)

        if not _coconut_match_check_12:  #314 (line in Coconut source)
            if _coconut_match_args_len == 1:  #314 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[0]  #314 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_102, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #314 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_fields(_coconut_match_temp_102, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #314 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #314 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_103[0]  #314 (line in Coconut source)
                        if not _coconut_match_kwargs:  #314 (line in Coconut source)
                            _coconut_match_check_12 = True  #314 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_103 is None:  #314 (line in Coconut source)
                        _coconut_match_check_12 = None  #314 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_102, XMLFeed, 'XMLFeed', 1, ())  #314 (line in Coconut source)
            if _coconut_match_check_12:  #314 (line in Coconut source)
                element = _coconut_match_set_name_element  #314 (line in Coconut source)

                return [(allText(category), attributeText("domain", category))  #315 (line in Coconut source)
                    for channel in findElements("channel", element)  #316 (line in Coconut source)
                    for category in findElements("category", channel)]  #317 (line in Coconut source)



        if not _coconut_match_check_12:  #300 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getFeedCategories', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_12 is None and _coconut_match_left_out_12)  #300 (line in Coconut source)




if TYPE_CHECKING:  #321 (line in Coconut source)
    @_coconut_tco  #321 (line in Coconut source)
    def getFeedGenerator(feed: Feed) -> Maybe[str]:  #321 (line in Coconut source)
        """
    getFeedGenerator :: FeedGetter Text
    """  #321 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_13() -> None:  #321 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #321 (line in Coconut source)
                pass  #321 (line in Coconut source)
            else:  #321 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #321 (line in Coconut source)
        _coconut_case_fields_52 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #326 (line in Coconut source)
        _coconut_case_fields_53 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
        _coconut_case_fields_54 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
        _coconut_case_fields_55 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #329 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #326 (line in Coconut source)
            _coconut_case_f_33 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #326 (line in Coconut source)
            return _coconut_case_f_33.feedGenerator.__bind__(((lambda _coconut_obj: _coconut_obj.genURI) if TYPE_CHECKING else _coconut.operator.attrgetter("genURI")))  #326 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #327 (line in Coconut source)
            _coconut_case_f_34 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #327 (line in Coconut source)
            return _coconut_case_f_34.rssChannel.rssGenerator  #327 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #328 (line in Coconut source)
            _coconut_case_f_35 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #328 (line in Coconut source)
            return _dublin_core(DC_Source(), _coconut_case_f_35.feedChannel.channelDC)  #328 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #331 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(  #329 (line in Coconut source)
                feed))[0]  #331 (line in Coconut source)
            return _in_channel(  #329 (line in Coconut source)
                _coconut_partial(_found_text, "generator"),  #330 (line in Coconut source)
                lambda feed: findChild(atomName("generator"), feed).__bind__(_coconut_partial(attributeText, "uri")),  #331 (line in Coconut source)
                element)  #332 (line in Coconut source)


        # Items:


        raise _coconut.NotImplementedError  #321 (line in Coconut source)
else:  #321 (line in Coconut source)
    @_coconut_tco  #321 (line in Coconut source)
    @_coconut_match_params('1 feed', {"feed": 'Feed', "return": 'Maybe[str]'})  #321 (line in Coconut source)
    def getFeedGenerator(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #321 (line in Coconut source)
        """
    getFeedGenerator :: FeedGetter Text
    """  #321 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #321 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #321 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #321 (line in Coconut source)
        if not _coconut_match_check_13:  #326 (line in Coconut source)
            if _coconut_match_args_len == 1:  #326 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[0]  #326 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_104, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #326 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_fields(_coconut_match_temp_104, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #326 (line in Coconut source)
                    if _coconut_match_temp_105 is not None:  #326 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_105[0]  #326 (line in Coconut source)
                        if not _coconut_match_kwargs:  #326 (line in Coconut source)
                            _coconut_match_check_13 = True  #326 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_105 is None:  #326 (line in Coconut source)
                        _coconut_match_check_13 = None  #326 (line in Coconut source)
                        _coconut_match_left_out_13 = (_coconut_match_temp_104, AtomFeed, 'AtomFeed', 1, ())  #326 (line in Coconut source)
            if _coconut_match_check_13:  #326 (line in Coconut source)
                f = _coconut_match_set_name_f  #326 (line in Coconut source)

                return _coconut_tail_call_of(f.feedGenerator.__bind__)(((lambda _coconut_obj: _coconut_obj.genURI) if TYPE_CHECKING else _coconut.operator.attrgetter("genURI")))  #326 (line in Coconut source)

        if not _coconut_match_check_13:  #327 (line in Coconut source)
            if _coconut_match_args_len == 1:  #327 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[0]  #327 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_106, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #327 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_fields(_coconut_match_temp_106, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #327 (line in Coconut source)
                    if _coconut_match_temp_107 is not None:  #327 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_107[0]  #327 (line in Coconut source)
                        if not _coconut_match_kwargs:  #327 (line in Coconut source)
                            _coconut_match_check_13 = True  #327 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_107 is None:  #327 (line in Coconut source)
                        _coconut_match_check_13 = None  #327 (line in Coconut source)
                        _coconut_match_left_out_13 = (_coconut_match_temp_106, RSSFeed, 'RSSFeed', 1, ())  #327 (line in Coconut source)
            if _coconut_match_check_13:  #327 (line in Coconut source)
                f = _coconut_match_set_name_f  #327 (line in Coconut source)

                return f.rssChannel.rssGenerator  #327 (line in Coconut source)

        if not _coconut_match_check_13:  #328 (line in Coconut source)
            if _coconut_match_args_len == 1:  #328 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[0]  #328 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_108, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #328 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_fields(_coconut_match_temp_108, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
                    if _coconut_match_temp_109 is not None:  #328 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_109[0]  #328 (line in Coconut source)
                        if not _coconut_match_kwargs:  #328 (line in Coconut source)
                            _coconut_match_check_13 = True  #328 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_109 is None:  #328 (line in Coconut source)
                        _coconut_match_check_13 = None  #328 (line in Coconut source)
                        _coconut_match_left_out_13 = (_coconut_match_temp_108, RSS1Feed, 'RSS1Feed', 1, ())  #328 (line in Coconut source)
            if _coconut_match_check_13:  #328 (line in Coconut source)
                f = _coconut_match_set_name_f  #328 (line in Coconut source)

                return _coconut_tail_call_of(_dublin_core)(DC_Source(), f.feedChannel.channelDC)  #328 (line in Coconut source)

        if not _coconut_match_check_13:  #329 (line in Coconut source)
            if _coconut_match_args_len == 1:  #329 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[0]  #329 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_110, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #329 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_fields(_coconut_match_temp_110, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #329 (line in Coconut source)
                    if _coconut_match_temp_111 is not None:  #329 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_111[0]  #329 (line in Coconut source)
                        if not _coconut_match_kwargs:  #329 (line in Coconut source)
                            _coconut_match_check_13 = True  #329 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_111 is None:  #329 (line in Coconut source)
                        _coconut_match_check_13 = None  #329 (line in Coconut source)
                        _coconut_match_left_out_13 = (_coconut_match_temp_110, XMLFeed, 'XMLFeed', 1, ())  #329 (line in Coconut source)
            if _coconut_match_check_13:  #329 (line in Coconut source)
                element = _coconut_match_set_name_element  #329 (line in Coconut source)

                return _coconut_tail_call_of(_in_channel)(_coconut_partial(  #329 (line in Coconut source)
                    _found_text, "generator"),  #330 (line in Coconut source)
                    lambda feed: findChild(atomName("generator"), feed).__bind__(_coconut_partial(attributeText, "uri")),  #331 (line in Coconut source)
                    element)  #332 (line in Coconut source)






        if not _coconut_match_check_13:  #321 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getFeedGenerator', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_13 is None and _coconut_match_left_out_13)  #321 (line in Coconut source)




if TYPE_CHECKING:  #339 (line in Coconut source)
    @_coconut_tco  #339 (line in Coconut source)
    def getItemTitle(item: Item) -> Maybe[str]:  #339 (line in Coconut source)
        """
    getItemTitle :: ItemGetter Text
    """  #339 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_14() -> None:  #339 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #339 (line in Coconut source)
                pass  #339 (line in Coconut source)
            else:  #339 (line in Coconut source)
                _coconut.match_must_be_total(item)  #339 (line in Coconut source)
        _coconut_case_fields_56 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #344 (line in Coconut source)
        _coconut_case_fields_57 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #345 (line in Coconut source)
        _coconut_case_fields_58 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #346 (line in Coconut source)
        _coconut_case_fields_59 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #347 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #344 (line in Coconut source)
            entry = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #344 (line in Coconut source)
            return Just(contentToStr(entry.entryTitle))  #344 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #345 (line in Coconut source)
            _coconut_case_i_0 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #345 (line in Coconut source)
            return _coconut_case_i_0.rssItemTitle  #345 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #346 (line in Coconut source)
            _coconut_case_i_1 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #346 (line in Coconut source)
            return Just(_coconut_case_i_1.itemTitle)  #346 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #347 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #347 (line in Coconut source)
            return _anywhere("title", "title", element)  #347 (line in Coconut source)


        raise _coconut.NotImplementedError  #339 (line in Coconut source)
else:  #339 (line in Coconut source)
    @_coconut_tco  #339 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'Item', "return": 'Maybe[str]'})  #339 (line in Coconut source)
    def getItemTitle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #339 (line in Coconut source)
        """
    getItemTitle :: ItemGetter Text
    """  #339 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #339 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #339 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #339 (line in Coconut source)
        if not _coconut_match_check_14:  #344 (line in Coconut source)
            if _coconut_match_args_len == 1:  #344 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[0]  #344 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_112, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #344 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_fields(_coconut_match_temp_112, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #344 (line in Coconut source)
                    if _coconut_match_temp_113 is not None:  #344 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_113[0]  #344 (line in Coconut source)
                        if not _coconut_match_kwargs:  #344 (line in Coconut source)
                            _coconut_match_check_14 = True  #344 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_113 is None:  #344 (line in Coconut source)
                        _coconut_match_check_14 = None  #344 (line in Coconut source)
                        _coconut_match_left_out_14 = (_coconut_match_temp_112, AtomItem, 'AtomItem', 1, ())  #344 (line in Coconut source)
            if _coconut_match_check_14:  #344 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #344 (line in Coconut source)

                return _coconut_tail_call_of(Just)(contentToStr(entry.entryTitle))  #344 (line in Coconut source)

        if not _coconut_match_check_14:  #345 (line in Coconut source)
            if _coconut_match_args_len == 1:  #345 (line in Coconut source)
                _coconut_match_temp_114 = _coconut_match_args[0]  #345 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_114, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #345 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_fields(_coconut_match_temp_114, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #345 (line in Coconut source)
                    if _coconut_match_temp_115 is not None:  #345 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_115[0]  #345 (line in Coconut source)
                        if not _coconut_match_kwargs:  #345 (line in Coconut source)
                            _coconut_match_check_14 = True  #345 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_115 is None:  #345 (line in Coconut source)
                        _coconut_match_check_14 = None  #345 (line in Coconut source)
                        _coconut_match_left_out_14 = (_coconut_match_temp_114, RSSItem, 'RSSItem', 1, ())  #345 (line in Coconut source)
            if _coconut_match_check_14:  #345 (line in Coconut source)
                i = _coconut_match_set_name_i  #345 (line in Coconut source)

                return i.rssItemTitle  #345 (line in Coconut source)

        if not _coconut_match_check_14:  #346 (line in Coconut source)
            if _coconut_match_args_len == 1:  #346 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[0]  #346 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_116, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #346 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_fields(_coconut_match_temp_116, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #346 (line in Coconut source)
                    if _coconut_match_temp_117 is not None:  #346 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_117[0]  #346 (line in Coconut source)
                        if not _coconut_match_kwargs:  #346 (line in Coconut source)
                            _coconut_match_check_14 = True  #346 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_117 is None:  #346 (line in Coconut source)
                        _coconut_match_check_14 = None  #346 (line in Coconut source)
                        _coconut_match_left_out_14 = (_coconut_match_temp_116, RSS1Item, 'RSS1Item', 1, ())  #346 (line in Coconut source)
            if _coconut_match_check_14:  #346 (line in Coconut source)
                i = _coconut_match_set_name_i  #346 (line in Coconut source)

                return _coconut_tail_call_of(Just)(i.itemTitle)  #346 (line in Coconut source)

        if not _coconut_match_check_14:  #347 (line in Coconut source)
            if _coconut_match_args_len == 1:  #347 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[0]  #347 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_118, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #347 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_match_fields(_coconut_match_temp_118, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #347 (line in Coconut source)
                    if _coconut_match_temp_119 is not None:  #347 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_119[0]  #347 (line in Coconut source)
                        if not _coconut_match_kwargs:  #347 (line in Coconut source)
                            _coconut_match_check_14 = True  #347 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_119 is None:  #347 (line in Coconut source)
                        _coconut_match_check_14 = None  #347 (line in Coconut source)
                        _coconut_match_left_out_14 = (_coconut_match_temp_118, XMLItem, 'XMLItem', 1, ())  #347 (line in Coconut source)
            if _coconut_match_check_14:  #347 (line in Coconut source)
                element = _coconut_match_set_name_element  #347 (line in Coconut source)

                return _coconut_tail_call_of(_anywhere)("title", "title", element)  #347 (line in Coconut source)



        if not _coconut_match_check_14:  #339 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getItemTitle', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_14 is None and _coconut_match_left_out_14)  #339 (line in Coconut source)




if TYPE_CHECKING:  #350 (line in Coconut source)
    @_coconut_tco  #350 (line in Coconut source)
    def getItemLink(item: Item) -> Maybe[str]:  #350 (line in Coconut source)
        """
    getItemLink :: ItemGetter Text
    """  #350 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_15() -> None:  #350 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #350 (line in Coconut source)
                pass  #350 (line in Coconut source)
            else:  #350 (line in Coconut source)
                _coconut.match_must_be_total(item)  #350 (line in Coconut source)
        _coconut_case_fields_60 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #355 (line in Coconut source)
        _coconut_case_fields_61 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #356 (line in Coconut source)
        _coconut_case_fields_62 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #357 (line in Coconut source)
        _coconut_case_fields_63 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #358 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #355 (line in Coconut source)
            entry = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #355 (line in Coconut source)
            return _html_link(entry.entryLinks)  #355 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #356 (line in Coconut source)
            _coconut_case_i_2 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #356 (line in Coconut source)
            return _coconut_case_i_2.rssItemLink  #356 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #357 (line in Coconut source)
            _coconut_case_i_3 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #357 (line in Coconut source)
            return Just(_coconut_case_i_3.itemLink)  #357 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #358 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #358 (line in Coconut source)
            return _found_text("link", element).__alt__(  #358 (line in Coconut source)
                findChild(atomName("link"), element).__bind__(_coconut_partial(attributeText, "href")))  #359 (line in Coconut source)


        raise _coconut.NotImplementedError  #350 (line in Coconut source)
else:  #350 (line in Coconut source)
    @_coconut_tco  #350 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'Item', "return": 'Maybe[str]'})  #350 (line in Coconut source)
    def getItemLink(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #350 (line in Coconut source)
        """
    getItemLink :: ItemGetter Text
    """  #350 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #350 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #350 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #350 (line in Coconut source)
        if not _coconut_match_check_15:  #355 (line in Coconut source)
            if _coconut_match_args_len == 1:  #355 (line in Coconut source)
                _coconut_match_temp_120 = _coconut_match_args[0]  #355 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_120, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #355 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_fields(_coconut_match_temp_120, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #355 (line in Coconut source)
                    if _coconut_match_temp_121 is not None:  #355 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_121[0]  #355 (line in Coconut source)
                        if not _coconut_match_kwargs:  #355 (line in Coconut source)
                            _coconut_match_check_15 = True  #355 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_121 is None:  #355 (line in Coconut source)
                        _coconut_match_check_15 = None  #355 (line in Coconut source)
                        _coconut_match_left_out_15 = (_coconut_match_temp_120, AtomItem, 'AtomItem', 1, ())  #355 (line in Coconut source)
            if _coconut_match_check_15:  #355 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #355 (line in Coconut source)

                return _coconut_tail_call_of(_html_link)(entry.entryLinks)  #355 (line in Coconut source)

        if not _coconut_match_check_15:  #356 (line in Coconut source)
            if _coconut_match_args_len == 1:  #356 (line in Coconut source)
                _coconut_match_temp_122 = _coconut_match_args[0]  #356 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_122, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #356 (line in Coconut source)
                    _coconut_match_temp_123 = _coconut_match_fields(_coconut_match_temp_122, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #356 (line in Coconut source)
                    if _coconut_match_temp_123 is not None:  #356 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_123[0]  #356 (line in Coconut source)
                        if not _coconut_match_kwargs:  #356 (line in Coconut source)
                            _coconut_match_check_15 = True  #356 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_123 is None:  #356 (line in Coconut source)
                        _coconut_match_check_15 = None  #356 (line in Coconut source)
                        _coconut_match_left_out_15 = (_coconut_match_temp_122, RSSItem, 'RSSItem', 1, ())  #356 (line in Coconut source)
            if _coconut_match_check_15:  #356 (line in Coconut source)
                i = _coconut_match_set_name_i  #356 (line in Coconut source)

                return i.rssItemLink  #356 (line in Coconut source)

        if not _coconut_match_check_15:  #357 (line in Coconut source)
            if _coconut_match_args_len == 1:  #357 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[0]  #357 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_124, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #357 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_fields(_coconut_match_temp_124, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #357 (line in Coconut source)
                    if _coconut_match_temp_125 is not None:  #357 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_125[0]  #357 (line in Coconut source)
                        if not _coconut_match_kwargs:  #357 (line in Coconut source)
                            _coconut_match_check_15 = True  #357 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_125 is None:  #357 (line in Coconut source)
                        _coconut_match_check_15 = None  #357 (line in Coconut source)
                        _coconut_match_left_out_15 = (_coconut_match_temp_124, RSS1Item, 'RSS1Item', 1, ())  #357 (line in Coconut source)
            if _coconut_match_check_15:  #357 (line in Coconut source)
                i = _coconut_match_set_name_i  #357 (line in Coconut source)

                return _coconut_tail_call_of(Just)(i.itemLink)  #357 (line in Coconut source)

        if not _coconut_match_check_15:  #358 (line in Coconut source)
            if _coconut_match_args_len == 1:  #358 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0]  #358 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_126, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #358 (line in Coconut source)
                    _coconut_match_temp_127 = _coconut_match_fields(_coconut_match_temp_126, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #358 (line in Coconut source)
                    if _coconut_match_temp_127 is not None:  #358 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_127[0]  #358 (line in Coconut source)
                        if not _coconut_match_kwargs:  #358 (line in Coconut source)
                            _coconut_match_check_15 = True  #358 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_127 is None:  #358 (line in Coconut source)
                        _coconut_match_check_15 = None  #358 (line in Coconut source)
                        _coconut_match_left_out_15 = (_coconut_match_temp_126, XMLItem, 'XMLItem', 1, ())  #358 (line in Coconut source)
            if _coconut_match_check_15:  #358 (line in Coconut source)
                element = _coconut_match_set_name_element  #358 (line in Coconut source)

                return _coconut_tail_call_of(_found_text("link", element).__alt__)(  #358 (line in Coconut source)
                    findChild(atomName("link"), element).__bind__(_coconut_partial(attributeText, "href")))  #359 (line in Coconut source)



        if not _coconut_match_check_15:  #350 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getItemLink', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_15 is None and _coconut_match_left_out_15)  #350 (line in Coconut source)




_DATE_FORMATS = (  #363 (line in Coconut source)
    "%Y-%m-%dT%H:%M:%S%Q%Z",  #364 (line in Coconut source)
    "%Y-%m-%dT%H:%M%Z",  #365 (line in Coconut source)
    "%Y-%m-%d",  #366 (line in Coconut source)
    rfc822DateFormat,  #367 (line in Coconut source)
    "%_d %b %Y %H:%M:%S %Z")  #368 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def getItemPublishDate(item: Item) -> Maybe[Maybe[UTCTime]]:  #372 (line in Coconut source)
    """
    getItemPublishDate :: ItemGetter (Maybe UTCTime)
    -- Just(Nothing) if there's a date that isn't in a known format (Haskell's
    --  can also give other types of times)
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(getItemPublishDateString(item).__fmap__)(parseFeedDate)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getItemPublishDate)  #372 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def parseFeedDate(date: str) -> Maybe[UTCTime]:  #381 (line in Coconut source)
    """
    parseFeedDate :: DateString -> Maybe UTCTime
    -- a date that's written as any kind of feed does (this isn't in
    --  Haskell's module)
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)(catMaybes([  #387 (line in Coconut source)
        asTypeOf(parseTimeM(UTCTime, True, defaultTimeLocale, fmt, date), nothing)  #388 (line in Coconut source)
        for fmt in _DATE_FORMATS]))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseFeedDate)  #381 (line in Coconut source)


if TYPE_CHECKING:  #393 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    def getItemPublishDateString(item: Item) -> Maybe[str]:  #393 (line in Coconut source)
        """
    getItemPublishDateString :: ItemGetter DateString
    """  #393 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_16() -> None:  #393 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #393 (line in Coconut source)
                pass  #393 (line in Coconut source)
            else:  #393 (line in Coconut source)
                _coconut.match_must_be_total(item)  #393 (line in Coconut source)
        _coconut_case_fields_64 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #398 (line in Coconut source)
        _coconut_case_fields_65 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #399 (line in Coconut source)
        _coconut_case_fields_66 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #400 (line in Coconut source)
        _coconut_case_fields_67 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #401 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #398 (line in Coconut source)
            entry = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #398 (line in Coconut source)
            return Just(entry.entryUpdated)  #398 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #399 (line in Coconut source)
            _coconut_case_i_4 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #399 (line in Coconut source)
            return _coconut_case_i_4.rssItemPubDate  #399 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #400 (line in Coconut source)
            _coconut_case_i_5 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #400 (line in Coconut source)
            return _dublin_core(DC_Date(), _coconut_case_i_5.itemDC)  #400 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #401 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #401 (line in Coconut source)
            return _anywhere("pubDate", "published", element)  #401 (line in Coconut source)


        #: getItemDate :: ItemGetter DateString
        raise _coconut.NotImplementedError  #393 (line in Coconut source)
else:  #393 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'Item', "return": 'Maybe[str]'})  #393 (line in Coconut source)
    def getItemPublishDateString(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #393 (line in Coconut source)
        """
    getItemPublishDateString :: ItemGetter DateString
    """  #393 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #393 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #393 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #393 (line in Coconut source)
        if not _coconut_match_check_16:  #398 (line in Coconut source)
            if _coconut_match_args_len == 1:  #398 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[0]  #398 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_128, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #398 (line in Coconut source)
                    _coconut_match_temp_129 = _coconut_match_fields(_coconut_match_temp_128, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #398 (line in Coconut source)
                    if _coconut_match_temp_129 is not None:  #398 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_129[0]  #398 (line in Coconut source)
                        if not _coconut_match_kwargs:  #398 (line in Coconut source)
                            _coconut_match_check_16 = True  #398 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_129 is None:  #398 (line in Coconut source)
                        _coconut_match_check_16 = None  #398 (line in Coconut source)
                        _coconut_match_left_out_16 = (_coconut_match_temp_128, AtomItem, 'AtomItem', 1, ())  #398 (line in Coconut source)
            if _coconut_match_check_16:  #398 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #398 (line in Coconut source)

                return _coconut_tail_call_of(Just)(entry.entryUpdated)  #398 (line in Coconut source)

        if not _coconut_match_check_16:  #399 (line in Coconut source)
            if _coconut_match_args_len == 1:  #399 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[0]  #399 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_130, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #399 (line in Coconut source)
                    _coconut_match_temp_131 = _coconut_match_fields(_coconut_match_temp_130, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #399 (line in Coconut source)
                    if _coconut_match_temp_131 is not None:  #399 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_131[0]  #399 (line in Coconut source)
                        if not _coconut_match_kwargs:  #399 (line in Coconut source)
                            _coconut_match_check_16 = True  #399 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_131 is None:  #399 (line in Coconut source)
                        _coconut_match_check_16 = None  #399 (line in Coconut source)
                        _coconut_match_left_out_16 = (_coconut_match_temp_130, RSSItem, 'RSSItem', 1, ())  #399 (line in Coconut source)
            if _coconut_match_check_16:  #399 (line in Coconut source)
                i = _coconut_match_set_name_i  #399 (line in Coconut source)

                return i.rssItemPubDate  #399 (line in Coconut source)

        if not _coconut_match_check_16:  #400 (line in Coconut source)
            if _coconut_match_args_len == 1:  #400 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[0]  #400 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_132, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #400 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut_match_fields(_coconut_match_temp_132, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #400 (line in Coconut source)
                    if _coconut_match_temp_133 is not None:  #400 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_133[0]  #400 (line in Coconut source)
                        if not _coconut_match_kwargs:  #400 (line in Coconut source)
                            _coconut_match_check_16 = True  #400 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_133 is None:  #400 (line in Coconut source)
                        _coconut_match_check_16 = None  #400 (line in Coconut source)
                        _coconut_match_left_out_16 = (_coconut_match_temp_132, RSS1Item, 'RSS1Item', 1, ())  #400 (line in Coconut source)
            if _coconut_match_check_16:  #400 (line in Coconut source)
                i = _coconut_match_set_name_i  #400 (line in Coconut source)

                return _coconut_tail_call_of(_dublin_core)(DC_Date(), i.itemDC)  #400 (line in Coconut source)

        if not _coconut_match_check_16:  #401 (line in Coconut source)
            if _coconut_match_args_len == 1:  #401 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[0]  #401 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_134, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #401 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_fields(_coconut_match_temp_134, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #401 (line in Coconut source)
                    if _coconut_match_temp_135 is not None:  #401 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_135[0]  #401 (line in Coconut source)
                        if not _coconut_match_kwargs:  #401 (line in Coconut source)
                            _coconut_match_check_16 = True  #401 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_135 is None:  #401 (line in Coconut source)
                        _coconut_match_check_16 = None  #401 (line in Coconut source)
                        _coconut_match_left_out_16 = (_coconut_match_temp_134, XMLItem, 'XMLItem', 1, ())  #401 (line in Coconut source)
            if _coconut_match_check_16:  #401 (line in Coconut source)
                element = _coconut_match_set_name_element  #401 (line in Coconut source)

                return _coconut_tail_call_of(_anywhere)("pubDate", "published", element)  #401 (line in Coconut source)




        if not _coconut_match_check_16:  #393 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getItemPublishDateString', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_16 is None and _coconut_match_left_out_16)  #393 (line in Coconut source)




getItemDate: _coconut.typing.Callable[[Item], Maybe[str]] = getItemPublishDateString  #405 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #405 (line in Coconut source)


if TYPE_CHECKING:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    def getItemAuthor(item: Item) -> Maybe[str]:  #408 (line in Coconut source)
        """
    getItemAuthor :: ItemGetter Text
    """  #408 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_17() -> None:  #408 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #408 (line in Coconut source)
                pass  #408 (line in Coconut source)
            else:  #408 (line in Coconut source)
                _coconut.match_must_be_total(item)  #408 (line in Coconut source)
        _coconut_case_fields_68 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #413 (line in Coconut source)
        _coconut_case_fields_69 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #414 (line in Coconut source)
        _coconut_case_fields_70 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #415 (line in Coconut source)
        _coconut_case_fields_71 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #416 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #413 (line in Coconut source)
            entry = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #413 (line in Coconut source)
            return listToMaybe([*map(((lambda _coconut_obj: _coconut_obj.personName) if TYPE_CHECKING else _coconut.operator.attrgetter("personName")), entry.entryAuthors),])  #413 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #414 (line in Coconut source)
            _coconut_case_i_6 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #414 (line in Coconut source)
            return _coconut_case_i_6.rssItemAuthor  #414 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #415 (line in Coconut source)
            _coconut_case_i_7 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #415 (line in Coconut source)
            return _dublin_core(DC_Creator(), _coconut_case_i_7.itemDC)  #415 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #416 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #416 (line in Coconut source)
            return _found_text("author", element).__alt__(  #416 (line in Coconut source)
                _atom_author(element))  #417 (line in Coconut source)


        raise _coconut.NotImplementedError  #408 (line in Coconut source)
else:  #408 (line in Coconut source)
    @_coconut_tco  #408 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'Item', "return": 'Maybe[str]'})  #408 (line in Coconut source)
    def getItemAuthor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #408 (line in Coconut source)
        """
    getItemAuthor :: ItemGetter Text
    """  #408 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #408 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #408 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #408 (line in Coconut source)
        if not _coconut_match_check_17:  #413 (line in Coconut source)
            if _coconut_match_args_len == 1:  #413 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[0]  #413 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_136, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #413 (line in Coconut source)
                    _coconut_match_temp_137 = _coconut_match_fields(_coconut_match_temp_136, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #413 (line in Coconut source)
                    if _coconut_match_temp_137 is not None:  #413 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_137[0]  #413 (line in Coconut source)
                        if not _coconut_match_kwargs:  #413 (line in Coconut source)
                            _coconut_match_check_17 = True  #413 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_137 is None:  #413 (line in Coconut source)
                        _coconut_match_check_17 = None  #413 (line in Coconut source)
                        _coconut_match_left_out_17 = (_coconut_match_temp_136, AtomItem, 'AtomItem', 1, ())  #413 (line in Coconut source)
            if _coconut_match_check_17:  #413 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #413 (line in Coconut source)

                return _coconut_tail_call_of(listToMaybe)([*map(((lambda _coconut_obj: _coconut_obj.personName) if TYPE_CHECKING else _coconut.operator.attrgetter("personName")), entry.entryAuthors),])  #413 (line in Coconut source)

        if not _coconut_match_check_17:  #414 (line in Coconut source)
            if _coconut_match_args_len == 1:  #414 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[0]  #414 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_138, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #414 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_fields(_coconut_match_temp_138, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #414 (line in Coconut source)
                    if _coconut_match_temp_139 is not None:  #414 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_139[0]  #414 (line in Coconut source)
                        if not _coconut_match_kwargs:  #414 (line in Coconut source)
                            _coconut_match_check_17 = True  #414 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_139 is None:  #414 (line in Coconut source)
                        _coconut_match_check_17 = None  #414 (line in Coconut source)
                        _coconut_match_left_out_17 = (_coconut_match_temp_138, RSSItem, 'RSSItem', 1, ())  #414 (line in Coconut source)
            if _coconut_match_check_17:  #414 (line in Coconut source)
                i = _coconut_match_set_name_i  #414 (line in Coconut source)

                return i.rssItemAuthor  #414 (line in Coconut source)

        if not _coconut_match_check_17:  #415 (line in Coconut source)
            if _coconut_match_args_len == 1:  #415 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[0]  #415 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_140, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #415 (line in Coconut source)
                    _coconut_match_temp_141 = _coconut_match_fields(_coconut_match_temp_140, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #415 (line in Coconut source)
                    if _coconut_match_temp_141 is not None:  #415 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_141[0]  #415 (line in Coconut source)
                        if not _coconut_match_kwargs:  #415 (line in Coconut source)
                            _coconut_match_check_17 = True  #415 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_141 is None:  #415 (line in Coconut source)
                        _coconut_match_check_17 = None  #415 (line in Coconut source)
                        _coconut_match_left_out_17 = (_coconut_match_temp_140, RSS1Item, 'RSS1Item', 1, ())  #415 (line in Coconut source)
            if _coconut_match_check_17:  #415 (line in Coconut source)
                i = _coconut_match_set_name_i  #415 (line in Coconut source)

                return _coconut_tail_call_of(_dublin_core)(DC_Creator(), i.itemDC)  #415 (line in Coconut source)

        if not _coconut_match_check_17:  #416 (line in Coconut source)
            if _coconut_match_args_len == 1:  #416 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[0]  #416 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_142, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #416 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut_match_fields(_coconut_match_temp_142, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #416 (line in Coconut source)
                    if _coconut_match_temp_143 is not None:  #416 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_143[0]  #416 (line in Coconut source)
                        if not _coconut_match_kwargs:  #416 (line in Coconut source)
                            _coconut_match_check_17 = True  #416 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_143 is None:  #416 (line in Coconut source)
                        _coconut_match_check_17 = None  #416 (line in Coconut source)
                        _coconut_match_left_out_17 = (_coconut_match_temp_142, XMLItem, 'XMLItem', 1, ())  #416 (line in Coconut source)
            if _coconut_match_check_17:  #416 (line in Coconut source)
                element = _coconut_match_set_name_element  #416 (line in Coconut source)

                return _coconut_tail_call_of(_found_text("author", element).__alt__)(  #416 (line in Coconut source)
                    _atom_author(element))  #417 (line in Coconut source)



        if not _coconut_match_check_17:  #408 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getItemAuthor', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_17 is None and _coconut_match_left_out_17)  #408 (line in Coconut source)




if TYPE_CHECKING:  #421 (line in Coconut source)
    @_coconut_tco  #421 (line in Coconut source)
    def getItemCommentLink(item: Item) -> Maybe[str]:  #421 (line in Coconut source)
        """
    getItemCommentLink :: ItemGetter URLString
    """  #421 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_18() -> None:  #421 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #421 (line in Coconut source)
                pass  #421 (line in Coconut source)
            else:  #421 (line in Coconut source)
                _coconut.match_must_be_total(item)  #421 (line in Coconut source)
        _coconut_case_fields_72 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #426 (line in Coconut source)
        _coconut_case_fields_73 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #427 (line in Coconut source)
        _coconut_case_fields_74 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #428 (line in Coconut source)
        _coconut_case_fields_75 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #429 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #426 (line in Coconut source)
            entry = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #426 (line in Coconut source)
            return _links("replies", entry.entryLinks).__fmap__(((lambda _coconut_obj: _coconut_obj.linkHref) if TYPE_CHECKING else _coconut.operator.attrgetter("linkHref")))  #426 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #427 (line in Coconut source)
            _coconut_case_i_8 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #427 (line in Coconut source)
            return _coconut_case_i_8.rssItemComments  #427 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #428 (line in Coconut source)
            _coconut_case_i_9 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #428 (line in Coconut source)
            return _dublin_core(DC_Relation(), _coconut_case_i_9.itemDC)  #428 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #429 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #429 (line in Coconut source)
            return _found_text("comments", element)  #429 (line in Coconut source)


        raise _coconut.NotImplementedError  #421 (line in Coconut source)
else:  #421 (line in Coconut source)
    @_coconut_tco  #421 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'Item', "return": 'Maybe[str]'})  #421 (line in Coconut source)
    def getItemCommentLink(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #421 (line in Coconut source)
        """
    getItemCommentLink :: ItemGetter URLString
    """  #421 (line in Coconut source)

        _coconut_match_check_18 = False  # type: _coconut.bool  #421 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #421 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #421 (line in Coconut source)
        if not _coconut_match_check_18:  #426 (line in Coconut source)
            if _coconut_match_args_len == 1:  #426 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_match_args[0]  #426 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_144, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #426 (line in Coconut source)
                    _coconut_match_temp_145 = _coconut_match_fields(_coconut_match_temp_144, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #426 (line in Coconut source)
                    if _coconut_match_temp_145 is not None:  #426 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_145[0]  #426 (line in Coconut source)
                        if not _coconut_match_kwargs:  #426 (line in Coconut source)
                            _coconut_match_check_18 = True  #426 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_145 is None:  #426 (line in Coconut source)
                        _coconut_match_check_18 = None  #426 (line in Coconut source)
                        _coconut_match_left_out_18 = (_coconut_match_temp_144, AtomItem, 'AtomItem', 1, ())  #426 (line in Coconut source)
            if _coconut_match_check_18:  #426 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #426 (line in Coconut source)

                return _coconut_tail_call_of(_links("replies", entry.entryLinks).__fmap__)(((lambda _coconut_obj: _coconut_obj.linkHref) if TYPE_CHECKING else _coconut.operator.attrgetter("linkHref")))  #426 (line in Coconut source)

        if not _coconut_match_check_18:  #427 (line in Coconut source)
            if _coconut_match_args_len == 1:  #427 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[0]  #427 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_146, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #427 (line in Coconut source)
                    _coconut_match_temp_147 = _coconut_match_fields(_coconut_match_temp_146, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #427 (line in Coconut source)
                    if _coconut_match_temp_147 is not None:  #427 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_147[0]  #427 (line in Coconut source)
                        if not _coconut_match_kwargs:  #427 (line in Coconut source)
                            _coconut_match_check_18 = True  #427 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_147 is None:  #427 (line in Coconut source)
                        _coconut_match_check_18 = None  #427 (line in Coconut source)
                        _coconut_match_left_out_18 = (_coconut_match_temp_146, RSSItem, 'RSSItem', 1, ())  #427 (line in Coconut source)
            if _coconut_match_check_18:  #427 (line in Coconut source)
                i = _coconut_match_set_name_i  #427 (line in Coconut source)

                return i.rssItemComments  #427 (line in Coconut source)

        if not _coconut_match_check_18:  #428 (line in Coconut source)
            if _coconut_match_args_len == 1:  #428 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[0]  #428 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_148, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #428 (line in Coconut source)
                    _coconut_match_temp_149 = _coconut_match_fields(_coconut_match_temp_148, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #428 (line in Coconut source)
                    if _coconut_match_temp_149 is not None:  #428 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_149[0]  #428 (line in Coconut source)
                        if not _coconut_match_kwargs:  #428 (line in Coconut source)
                            _coconut_match_check_18 = True  #428 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_149 is None:  #428 (line in Coconut source)
                        _coconut_match_check_18 = None  #428 (line in Coconut source)
                        _coconut_match_left_out_18 = (_coconut_match_temp_148, RSS1Item, 'RSS1Item', 1, ())  #428 (line in Coconut source)
            if _coconut_match_check_18:  #428 (line in Coconut source)
                i = _coconut_match_set_name_i  #428 (line in Coconut source)

                return _coconut_tail_call_of(_dublin_core)(DC_Relation(), i.itemDC)  #428 (line in Coconut source)

        if not _coconut_match_check_18:  #429 (line in Coconut source)
            if _coconut_match_args_len == 1:  #429 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[0]  #429 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_150, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #429 (line in Coconut source)
                    _coconut_match_temp_151 = _coconut_match_fields(_coconut_match_temp_150, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #429 (line in Coconut source)
                    if _coconut_match_temp_151 is not None:  #429 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_151[0]  #429 (line in Coconut source)
                        if not _coconut_match_kwargs:  #429 (line in Coconut source)
                            _coconut_match_check_18 = True  #429 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_151 is None:  #429 (line in Coconut source)
                        _coconut_match_check_18 = None  #429 (line in Coconut source)
                        _coconut_match_left_out_18 = (_coconut_match_temp_150, XMLItem, 'XMLItem', 1, ())  #429 (line in Coconut source)
            if _coconut_match_check_18:  #429 (line in Coconut source)
                element = _coconut_match_set_name_element  #429 (line in Coconut source)

                return _coconut_tail_call_of(_found_text)("comments", element)  #429 (line in Coconut source)



        if not _coconut_match_check_18:  #421 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getItemCommentLink', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_18 is None and _coconut_match_left_out_18)  #421 (line in Coconut source)




if TYPE_CHECKING:  #432 (line in Coconut source)
    @_coconut_tco  #432 (line in Coconut source)
    def getItemEnclosure(item: Item) -> Maybe[(_coconut.typing.Tuple[str, Maybe[str], Maybe[int]])]:  #432 (line in Coconut source)
        """
    getItemEnclosure :: ItemGetter (URI, Maybe Text, Maybe Integer)
    -- an attached file's address, type, and length
    """  #432 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_19() -> None:  #432 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #432 (line in Coconut source)
                pass  #432 (line in Coconut source)
            else:  #432 (line in Coconut source)
                _coconut.match_must_be_total(item)  #432 (line in Coconut source)
        _coconut_case_fields_76 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #438 (line in Coconut source)
        _coconut_case_fields_77 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #441 (line in Coconut source)
        _coconut_case_fields_78 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #444 (line in Coconut source)
        _coconut_case_fields_79 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #448 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #438 (line in Coconut source)
            entry = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #438 (line in Coconut source)
            return _links("enclosure", entry.entryLinks).__fmap__(  #438 (line in Coconut source)
                lambda link: (link.linkHref, link.linkType, link.linkLength.__bind__(readInt)))  #439 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #441 (line in Coconut source)
            _coconut_case_i_10 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #441 (line in Coconut source)
            return _coconut_case_i_10.rssItemEnclosure.__fmap__(  #441 (line in Coconut source)
                lambda e: (e.rssEnclosureURL, Just(e.rssEnclosureType), e.rssEnclosureLength))  #442 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #444 (line in Coconut source)
            _coconut_case_i_11 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #444 (line in Coconut source)
            return listToMaybe([  #444 (line in Coconut source)
                (fromMaybe("", content.contentURI), content.contentFormat, nothing)  #445 (line in Coconut source)
                for content in _coconut_case_i_11.itemContent])  #446 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #448 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #448 (line in Coconut source)
            return findElement("enclosure", element).__fmap__(lambda e: (  #448 (line in Coconut source)
                fromMaybe("", attributeText("url", e)),  #449 (line in Coconut source)
                attributeText("type", e),  #450 (line in Coconut source)
                attributeText("length", e).__bind__(readInt)))  #451 (line in Coconut source)


        raise _coconut.NotImplementedError  #432 (line in Coconut source)
else:  #432 (line in Coconut source)
    @_coconut_tco  #432 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'Item', "return": 'Maybe[(_coconut.typing.Tuple[str, Maybe[str], Maybe[int]])]'})  #432 (line in Coconut source)
    def getItemEnclosure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #432 (line in Coconut source)
        """
    getItemEnclosure :: ItemGetter (URI, Maybe Text, Maybe Integer)
    -- an attached file's address, type, and length
    """  #432 (line in Coconut source)

        _coconut_match_check_19 = False  # type: _coconut.bool  #432 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #432 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #432 (line in Coconut source)
        if not _coconut_match_check_19:  #438 (line in Coconut source)
            if _coconut_match_args_len == 1:  #438 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[0]  #438 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_152, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #438 (line in Coconut source)
                    _coconut_match_temp_153 = _coconut_match_fields(_coconut_match_temp_152, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #438 (line in Coconut source)
                    if _coconut_match_temp_153 is not None:  #438 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_153[0]  #438 (line in Coconut source)
                        if not _coconut_match_kwargs:  #438 (line in Coconut source)
                            _coconut_match_check_19 = True  #438 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_153 is None:  #438 (line in Coconut source)
                        _coconut_match_check_19 = None  #438 (line in Coconut source)
                        _coconut_match_left_out_19 = (_coconut_match_temp_152, AtomItem, 'AtomItem', 1, ())  #438 (line in Coconut source)
            if _coconut_match_check_19:  #438 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #438 (line in Coconut source)

                return _coconut_tail_call_of(_links("enclosure", entry.entryLinks).__fmap__)(  #438 (line in Coconut source)
                    lambda link: (link.linkHref, link.linkType, link.linkLength.__bind__(readInt)))  #439 (line in Coconut source)

        if not _coconut_match_check_19:  #441 (line in Coconut source)
            if _coconut_match_args_len == 1:  #441 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[0]  #441 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_154, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #441 (line in Coconut source)
                    _coconut_match_temp_155 = _coconut_match_fields(_coconut_match_temp_154, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #441 (line in Coconut source)
                    if _coconut_match_temp_155 is not None:  #441 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_155[0]  #441 (line in Coconut source)
                        if not _coconut_match_kwargs:  #441 (line in Coconut source)
                            _coconut_match_check_19 = True  #441 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_155 is None:  #441 (line in Coconut source)
                        _coconut_match_check_19 = None  #441 (line in Coconut source)
                        _coconut_match_left_out_19 = (_coconut_match_temp_154, RSSItem, 'RSSItem', 1, ())  #441 (line in Coconut source)
            if _coconut_match_check_19:  #441 (line in Coconut source)
                i = _coconut_match_set_name_i  #441 (line in Coconut source)

                return _coconut_tail_call_of(i.rssItemEnclosure.__fmap__)(  #441 (line in Coconut source)
                    lambda e: (e.rssEnclosureURL, Just(e.rssEnclosureType), e.rssEnclosureLength))  #442 (line in Coconut source)

        if not _coconut_match_check_19:  #444 (line in Coconut source)
            if _coconut_match_args_len == 1:  #444 (line in Coconut source)
                _coconut_match_temp_156 = _coconut_match_args[0]  #444 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_156, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #444 (line in Coconut source)
                    _coconut_match_temp_157 = _coconut_match_fields(_coconut_match_temp_156, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #444 (line in Coconut source)
                    if _coconut_match_temp_157 is not None:  #444 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_157[0]  #444 (line in Coconut source)
                        if not _coconut_match_kwargs:  #444 (line in Coconut source)
                            _coconut_match_check_19 = True  #444 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_157 is None:  #444 (line in Coconut source)
                        _coconut_match_check_19 = None  #444 (line in Coconut source)
                        _coconut_match_left_out_19 = (_coconut_match_temp_156, RSS1Item, 'RSS1Item', 1, ())  #444 (line in Coconut source)
            if _coconut_match_check_19:  #444 (line in Coconut source)
                i = _coconut_match_set_name_i  #444 (line in Coconut source)

                return _coconut_tail_call_of(listToMaybe)([  #444 (line in Coconut source)
                    (fromMaybe("", content.contentURI), content.contentFormat, nothing)  #445 (line in Coconut source)
                    for content in i.itemContent])  #446 (line in Coconut source)

        if not _coconut_match_check_19:  #448 (line in Coconut source)
            if _coconut_match_args_len == 1:  #448 (line in Coconut source)
                _coconut_match_temp_158 = _coconut_match_args[0]  #448 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_158, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #448 (line in Coconut source)
                    _coconut_match_temp_159 = _coconut_match_fields(_coconut_match_temp_158, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #448 (line in Coconut source)
                    if _coconut_match_temp_159 is not None:  #448 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_159[0]  #448 (line in Coconut source)
                        if not _coconut_match_kwargs:  #448 (line in Coconut source)
                            _coconut_match_check_19 = True  #448 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_159 is None:  #448 (line in Coconut source)
                        _coconut_match_check_19 = None  #448 (line in Coconut source)
                        _coconut_match_left_out_19 = (_coconut_match_temp_158, XMLItem, 'XMLItem', 1, ())  #448 (line in Coconut source)
            if _coconut_match_check_19:  #448 (line in Coconut source)
                element = _coconut_match_set_name_element  #448 (line in Coconut source)

                return _coconut_tail_call_of(findElement("enclosure", element).__fmap__)(lambda e: (  #448 (line in Coconut source)
                    fromMaybe("", attributeText("url", e)),  #449 (line in Coconut source)
                    attributeText("type", e),  #450 (line in Coconut source)
                    attributeText("length", e).__bind__(readInt)))  #451 (line in Coconut source)



        if not _coconut_match_check_19:  #432 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getItemEnclosure', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_19 is None and _coconut_match_left_out_19)  #432 (line in Coconut source)




if TYPE_CHECKING:  #455 (line in Coconut source)
    @_coconut_tco  #455 (line in Coconut source)
    def getItemFeedLink(item: Item) -> Maybe[str]:  #455 (line in Coconut source)
        """
    getItemFeedLink :: ItemGetter URLString
    -- the feed that it's from
    """  #455 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_20() -> None:  #455 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #455 (line in Coconut source)
                pass  #455 (line in Coconut source)
            else:  #455 (line in Coconut source)
                _coconut.match_must_be_total(item)  #455 (line in Coconut source)
        _coconut_case_fields_80 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #461 (line in Coconut source)
        _coconut_case_fields_81 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #462 (line in Coconut source)
        _coconut_case_fields_82 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #463 (line in Coconut source)
        _coconut_case_fields_83 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #464 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #461 (line in Coconut source)
            entry = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #461 (line in Coconut source)
            return entry.entrySource.__bind__(((lambda _coconut_obj: _coconut_obj.sourceId) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceId")))  #461 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #462 (line in Coconut source)
            i = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #462 (line in Coconut source)
            return i.rssItemSource.__fmap__(((lambda _coconut_obj: _coconut_obj.rssSourceURL) if TYPE_CHECKING else _coconut.operator.attrgetter("rssSourceURL")))  #462 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #463 (line in Coconut source)
            return nothing  #463 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #464 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #464 (line in Coconut source)
            return findElement("source", element).__bind__(  #464 (line in Coconut source)
                _coconut_partial(attributeText, "url"))  #465 (line in Coconut source)


        raise _coconut.NotImplementedError  #455 (line in Coconut source)
else:  #455 (line in Coconut source)
    @_coconut_tco  #455 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'Item', "return": 'Maybe[str]'})  #455 (line in Coconut source)
    def getItemFeedLink(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #455 (line in Coconut source)
        """
    getItemFeedLink :: ItemGetter URLString
    -- the feed that it's from
    """  #455 (line in Coconut source)

        _coconut_match_check_20 = False  # type: _coconut.bool  #455 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #455 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #455 (line in Coconut source)
        if not _coconut_match_check_20:  #461 (line in Coconut source)
            if _coconut_match_args_len == 1:  #461 (line in Coconut source)
                _coconut_match_temp_160 = _coconut_match_args[0]  #461 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_160, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #461 (line in Coconut source)
                    _coconut_match_temp_161 = _coconut_match_fields(_coconut_match_temp_160, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #461 (line in Coconut source)
                    if _coconut_match_temp_161 is not None:  #461 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_161[0]  #461 (line in Coconut source)
                        if not _coconut_match_kwargs:  #461 (line in Coconut source)
                            _coconut_match_check_20 = True  #461 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_161 is None:  #461 (line in Coconut source)
                        _coconut_match_check_20 = None  #461 (line in Coconut source)
                        _coconut_match_left_out_20 = (_coconut_match_temp_160, AtomItem, 'AtomItem', 1, ())  #461 (line in Coconut source)
            if _coconut_match_check_20:  #461 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #461 (line in Coconut source)

                return _coconut_tail_call_of(entry.entrySource.__bind__)(((lambda _coconut_obj: _coconut_obj.sourceId) if TYPE_CHECKING else _coconut.operator.attrgetter("sourceId")))  #461 (line in Coconut source)

        if not _coconut_match_check_20:  #462 (line in Coconut source)
            if _coconut_match_args_len == 1:  #462 (line in Coconut source)
                _coconut_match_temp_162 = _coconut_match_args[0]  #462 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_162, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #462 (line in Coconut source)
                    _coconut_match_temp_163 = _coconut_match_fields(_coconut_match_temp_162, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #462 (line in Coconut source)
                    if _coconut_match_temp_163 is not None:  #462 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_163[0]  #462 (line in Coconut source)
                        if not _coconut_match_kwargs:  #462 (line in Coconut source)
                            _coconut_match_check_20 = True  #462 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_163 is None:  #462 (line in Coconut source)
                        _coconut_match_check_20 = None  #462 (line in Coconut source)
                        _coconut_match_left_out_20 = (_coconut_match_temp_162, RSSItem, 'RSSItem', 1, ())  #462 (line in Coconut source)
            if _coconut_match_check_20:  #462 (line in Coconut source)
                i = _coconut_match_set_name_i  #462 (line in Coconut source)

                return _coconut_tail_call_of(i.rssItemSource.__fmap__)(((lambda _coconut_obj: _coconut_obj.rssSourceURL) if TYPE_CHECKING else _coconut.operator.attrgetter("rssSourceURL")))  #462 (line in Coconut source)

        if not _coconut_match_check_20:  #463 (line in Coconut source)
            if _coconut_match_args_len == 1:  #463 (line in Coconut source)
                _coconut_match_temp_164 = _coconut_match_args[0]  #463 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_164, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #463 (line in Coconut source)
                    _coconut_match_temp_165 = _coconut_match_fields(_coconut_match_temp_164, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #463 (line in Coconut source)
                    if _coconut_match_temp_165 is not None:  #463 (line in Coconut source)
                        if not _coconut_match_kwargs:  #463 (line in Coconut source)
                            _coconut_match_check_20 = True  #463 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_165 is None:  #463 (line in Coconut source)
                        _coconut_match_check_20 = None  #463 (line in Coconut source)
                        _coconut_match_left_out_20 = (_coconut_match_temp_164, RSS1Item, 'RSS1Item', 1, ())  #463 (line in Coconut source)
            if _coconut_match_check_20:  #463 (line in Coconut source)

                return nothing  #463 (line in Coconut source)

        if not _coconut_match_check_20:  #464 (line in Coconut source)
            if _coconut_match_args_len == 1:  #464 (line in Coconut source)
                _coconut_match_temp_166 = _coconut_match_args[0]  #464 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_166, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #464 (line in Coconut source)
                    _coconut_match_temp_167 = _coconut_match_fields(_coconut_match_temp_166, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #464 (line in Coconut source)
                    if _coconut_match_temp_167 is not None:  #464 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_167[0]  #464 (line in Coconut source)
                        if not _coconut_match_kwargs:  #464 (line in Coconut source)
                            _coconut_match_check_20 = True  #464 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_167 is None:  #464 (line in Coconut source)
                        _coconut_match_check_20 = None  #464 (line in Coconut source)
                        _coconut_match_left_out_20 = (_coconut_match_temp_166, XMLItem, 'XMLItem', 1, ())  #464 (line in Coconut source)
            if _coconut_match_check_20:  #464 (line in Coconut source)
                element = _coconut_match_set_name_element  #464 (line in Coconut source)

                return _coconut_tail_call_of(findElement("source", element).__bind__)(_coconut_partial(  #464 (line in Coconut source)
                    attributeText, "url"))  #465 (line in Coconut source)



        if not _coconut_match_check_20:  #455 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getItemFeedLink', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_20 is None and _coconut_match_left_out_20)  #455 (line in Coconut source)




if TYPE_CHECKING:  #469 (line in Coconut source)
    @_coconut_tco  #469 (line in Coconut source)
    def getItemId(item: Item) -> Maybe[(_coconut.typing.Tuple[bool, str])]:  #469 (line in Coconut source)
        """
    getItemId :: ItemGetter (Bool, Text)
    -- and whether it's a URL
    """  #469 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_21() -> None:  #469 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #469 (line in Coconut source)
                pass  #469 (line in Coconut source)
            else:  #469 (line in Coconut source)
                _coconut.match_must_be_total(item)  #469 (line in Coconut source)
        _coconut_case_fields_84 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #475 (line in Coconut source)
        _coconut_case_fields_85 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #476 (line in Coconut source)
        _coconut_case_fields_86 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #479 (line in Coconut source)
        _coconut_case_fields_87 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #482 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #475 (line in Coconut source)
            entry = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #475 (line in Coconut source)
            return Just((True, entry.entryId))  #475 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #476 (line in Coconut source)
            _coconut_case_i_12 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #476 (line in Coconut source)
            return _coconut_case_i_12.rssItemGuid.__fmap__(  #476 (line in Coconut source)
                lambda guid: (fromMaybe(True, guid.rssGuidPermanentURL), guid.rssGuidValue))  #477 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #479 (line in Coconut source)
            _coconut_case_i_13 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #479 (line in Coconut source)
            return _dublin_core(DC_Identifier(), _coconut_case_i_13.itemDC).__fmap__(  #479 (line in Coconut source)
                lambda uri: (True, uri))  #480 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #482 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #482 (line in Coconut source)
            return _anywhere("guid", "id", element).__fmap__(  #482 (line in Coconut source)
                lambda uri: (True, uri))  #483 (line in Coconut source)


        raise _coconut.NotImplementedError  #469 (line in Coconut source)
else:  #469 (line in Coconut source)
    @_coconut_tco  #469 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'Item', "return": 'Maybe[(_coconut.typing.Tuple[bool, str])]'})  #469 (line in Coconut source)
    def getItemId(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #469 (line in Coconut source)
        """
    getItemId :: ItemGetter (Bool, Text)
    -- and whether it's a URL
    """  #469 (line in Coconut source)

        _coconut_match_check_21 = False  # type: _coconut.bool  #469 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #469 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #469 (line in Coconut source)
        if not _coconut_match_check_21:  #475 (line in Coconut source)
            if _coconut_match_args_len == 1:  #475 (line in Coconut source)
                _coconut_match_temp_168 = _coconut_match_args[0]  #475 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_168, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #475 (line in Coconut source)
                    _coconut_match_temp_169 = _coconut_match_fields(_coconut_match_temp_168, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #475 (line in Coconut source)
                    if _coconut_match_temp_169 is not None:  #475 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_169[0]  #475 (line in Coconut source)
                        if not _coconut_match_kwargs:  #475 (line in Coconut source)
                            _coconut_match_check_21 = True  #475 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_169 is None:  #475 (line in Coconut source)
                        _coconut_match_check_21 = None  #475 (line in Coconut source)
                        _coconut_match_left_out_21 = (_coconut_match_temp_168, AtomItem, 'AtomItem', 1, ())  #475 (line in Coconut source)
            if _coconut_match_check_21:  #475 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #475 (line in Coconut source)

                return _coconut_tail_call_of(Just)((True, entry.entryId))  #475 (line in Coconut source)

        if not _coconut_match_check_21:  #476 (line in Coconut source)
            if _coconut_match_args_len == 1:  #476 (line in Coconut source)
                _coconut_match_temp_170 = _coconut_match_args[0]  #476 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_170, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #476 (line in Coconut source)
                    _coconut_match_temp_171 = _coconut_match_fields(_coconut_match_temp_170, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #476 (line in Coconut source)
                    if _coconut_match_temp_171 is not None:  #476 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_171[0]  #476 (line in Coconut source)
                        if not _coconut_match_kwargs:  #476 (line in Coconut source)
                            _coconut_match_check_21 = True  #476 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_171 is None:  #476 (line in Coconut source)
                        _coconut_match_check_21 = None  #476 (line in Coconut source)
                        _coconut_match_left_out_21 = (_coconut_match_temp_170, RSSItem, 'RSSItem', 1, ())  #476 (line in Coconut source)
            if _coconut_match_check_21:  #476 (line in Coconut source)
                i = _coconut_match_set_name_i  #476 (line in Coconut source)

                return _coconut_tail_call_of(i.rssItemGuid.__fmap__)(  #476 (line in Coconut source)
                    lambda guid: (fromMaybe(True, guid.rssGuidPermanentURL), guid.rssGuidValue))  #477 (line in Coconut source)

        if not _coconut_match_check_21:  #479 (line in Coconut source)
            if _coconut_match_args_len == 1:  #479 (line in Coconut source)
                _coconut_match_temp_172 = _coconut_match_args[0]  #479 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_172, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #479 (line in Coconut source)
                    _coconut_match_temp_173 = _coconut_match_fields(_coconut_match_temp_172, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #479 (line in Coconut source)
                    if _coconut_match_temp_173 is not None:  #479 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_173[0]  #479 (line in Coconut source)
                        if not _coconut_match_kwargs:  #479 (line in Coconut source)
                            _coconut_match_check_21 = True  #479 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_173 is None:  #479 (line in Coconut source)
                        _coconut_match_check_21 = None  #479 (line in Coconut source)
                        _coconut_match_left_out_21 = (_coconut_match_temp_172, RSS1Item, 'RSS1Item', 1, ())  #479 (line in Coconut source)
            if _coconut_match_check_21:  #479 (line in Coconut source)
                i = _coconut_match_set_name_i  #479 (line in Coconut source)

                return _coconut_tail_call_of(_dublin_core(DC_Identifier(), i.itemDC).__fmap__)(  #479 (line in Coconut source)
                    lambda uri: (True, uri))  #480 (line in Coconut source)

        if not _coconut_match_check_21:  #482 (line in Coconut source)
            if _coconut_match_args_len == 1:  #482 (line in Coconut source)
                _coconut_match_temp_174 = _coconut_match_args[0]  #482 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_174, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #482 (line in Coconut source)
                    _coconut_match_temp_175 = _coconut_match_fields(_coconut_match_temp_174, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #482 (line in Coconut source)
                    if _coconut_match_temp_175 is not None:  #482 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_175[0]  #482 (line in Coconut source)
                        if not _coconut_match_kwargs:  #482 (line in Coconut source)
                            _coconut_match_check_21 = True  #482 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_175 is None:  #482 (line in Coconut source)
                        _coconut_match_check_21 = None  #482 (line in Coconut source)
                        _coconut_match_left_out_21 = (_coconut_match_temp_174, XMLItem, 'XMLItem', 1, ())  #482 (line in Coconut source)
            if _coconut_match_check_21:  #482 (line in Coconut source)
                element = _coconut_match_set_name_element  #482 (line in Coconut source)

                return _coconut_tail_call_of(_anywhere("guid", "id", element).__fmap__)(  #482 (line in Coconut source)
                    lambda uri: (True, uri))  #483 (line in Coconut source)



        if not _coconut_match_check_21:  #469 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getItemId', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_21 is None and _coconut_match_left_out_21)  #469 (line in Coconut source)




if TYPE_CHECKING:  #487 (line in Coconut source)
    def getItemCategories(item: Item) -> _coconut.typing.Sequence[str]:  #487 (line in Coconut source)
        """
    getItemCategories :: Item -> [Text]
    """  #487 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_22() -> None:  #487 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #487 (line in Coconut source)
                pass  #487 (line in Coconut source)
            else:  #487 (line in Coconut source)
                _coconut.match_must_be_total(item)  #487 (line in Coconut source)
        _coconut_case_fields_88 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #492 (line in Coconut source)
        _coconut_case_fields_89 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #493 (line in Coconut source)
        _coconut_case_fields_90 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #494 (line in Coconut source)
        _coconut_case_fields_91 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #498 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #492 (line in Coconut source)
            entry = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #492 (line in Coconut source)
            return [*map(((lambda _coconut_obj: _coconut_obj.catTerm) if TYPE_CHECKING else _coconut.operator.attrgetter("catTerm")), entry.entryCategories),]  #492 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #493 (line in Coconut source)
            _coconut_case_i_14 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #493 (line in Coconut source)
            return [*map(((lambda _coconut_obj: _coconut_obj.rssCategoryValue) if TYPE_CHECKING else _coconut.operator.attrgetter("rssCategoryValue")), _coconut_case_i_14.rssItemCategories),]  #493 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #494 (line in Coconut source)
            _coconut_case_i_15 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #494 (line in Coconut source)
            return [word for found in _coconut_case_i_15.itemDC if found.dcElt == DC_Subject()  #495 (line in Coconut source)
                for word in found.dcText.split()]  #496 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #498 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #498 (line in Coconut source)
            return [*map(allText, findElements("category", element)),]  #498 (line in Coconut source)


        raise _coconut.NotImplementedError  #487 (line in Coconut source)
else:  #487 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'Item', "return": '_coconut.typing.Sequence[str]'})  #487 (line in Coconut source)
    def getItemCategories(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #487 (line in Coconut source)
        """
    getItemCategories :: Item -> [Text]
    """  #487 (line in Coconut source)

        _coconut_match_check_22 = False  # type: _coconut.bool  #487 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #487 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #487 (line in Coconut source)
        if not _coconut_match_check_22:  #492 (line in Coconut source)
            if _coconut_match_args_len == 1:  #492 (line in Coconut source)
                _coconut_match_temp_176 = _coconut_match_args[0]  #492 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_176, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #492 (line in Coconut source)
                    _coconut_match_temp_177 = _coconut_match_fields(_coconut_match_temp_176, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #492 (line in Coconut source)
                    if _coconut_match_temp_177 is not None:  #492 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_177[0]  #492 (line in Coconut source)
                        if not _coconut_match_kwargs:  #492 (line in Coconut source)
                            _coconut_match_check_22 = True  #492 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_177 is None:  #492 (line in Coconut source)
                        _coconut_match_check_22 = None  #492 (line in Coconut source)
                        _coconut_match_left_out_22 = (_coconut_match_temp_176, AtomItem, 'AtomItem', 1, ())  #492 (line in Coconut source)
            if _coconut_match_check_22:  #492 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #492 (line in Coconut source)

                return [*map(((lambda _coconut_obj: _coconut_obj.catTerm) if TYPE_CHECKING else _coconut.operator.attrgetter("catTerm")), entry.entryCategories),]  #492 (line in Coconut source)

        if not _coconut_match_check_22:  #493 (line in Coconut source)
            if _coconut_match_args_len == 1:  #493 (line in Coconut source)
                _coconut_match_temp_178 = _coconut_match_args[0]  #493 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_178, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #493 (line in Coconut source)
                    _coconut_match_temp_179 = _coconut_match_fields(_coconut_match_temp_178, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #493 (line in Coconut source)
                    if _coconut_match_temp_179 is not None:  #493 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_179[0]  #493 (line in Coconut source)
                        if not _coconut_match_kwargs:  #493 (line in Coconut source)
                            _coconut_match_check_22 = True  #493 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_179 is None:  #493 (line in Coconut source)
                        _coconut_match_check_22 = None  #493 (line in Coconut source)
                        _coconut_match_left_out_22 = (_coconut_match_temp_178, RSSItem, 'RSSItem', 1, ())  #493 (line in Coconut source)
            if _coconut_match_check_22:  #493 (line in Coconut source)
                i = _coconut_match_set_name_i  #493 (line in Coconut source)

                return [*map(((lambda _coconut_obj: _coconut_obj.rssCategoryValue) if TYPE_CHECKING else _coconut.operator.attrgetter("rssCategoryValue")), i.rssItemCategories),]  #493 (line in Coconut source)

        if not _coconut_match_check_22:  #494 (line in Coconut source)
            if _coconut_match_args_len == 1:  #494 (line in Coconut source)
                _coconut_match_temp_180 = _coconut_match_args[0]  #494 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_180, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #494 (line in Coconut source)
                    _coconut_match_temp_181 = _coconut_match_fields(_coconut_match_temp_180, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #494 (line in Coconut source)
                    if _coconut_match_temp_181 is not None:  #494 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_181[0]  #494 (line in Coconut source)
                        if not _coconut_match_kwargs:  #494 (line in Coconut source)
                            _coconut_match_check_22 = True  #494 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_181 is None:  #494 (line in Coconut source)
                        _coconut_match_check_22 = None  #494 (line in Coconut source)
                        _coconut_match_left_out_22 = (_coconut_match_temp_180, RSS1Item, 'RSS1Item', 1, ())  #494 (line in Coconut source)
            if _coconut_match_check_22:  #494 (line in Coconut source)
                i = _coconut_match_set_name_i  #494 (line in Coconut source)

                return [word for found in i.itemDC if found.dcElt == DC_Subject()  #495 (line in Coconut source)
                    for word in found.dcText.split()]  #496 (line in Coconut source)

        if not _coconut_match_check_22:  #498 (line in Coconut source)
            if _coconut_match_args_len == 1:  #498 (line in Coconut source)
                _coconut_match_temp_182 = _coconut_match_args[0]  #498 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_182, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #498 (line in Coconut source)
                    _coconut_match_temp_183 = _coconut_match_fields(_coconut_match_temp_182, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #498 (line in Coconut source)
                    if _coconut_match_temp_183 is not None:  #498 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_183[0]  #498 (line in Coconut source)
                        if not _coconut_match_kwargs:  #498 (line in Coconut source)
                            _coconut_match_check_22 = True  #498 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_183 is None:  #498 (line in Coconut source)
                        _coconut_match_check_22 = None  #498 (line in Coconut source)
                        _coconut_match_left_out_22 = (_coconut_match_temp_182, XMLItem, 'XMLItem', 1, ())  #498 (line in Coconut source)
            if _coconut_match_check_22:  #498 (line in Coconut source)
                element = _coconut_match_set_name_element  #498 (line in Coconut source)

                return [*map(allText, findElements("category", element)),]  #498 (line in Coconut source)



        if not _coconut_match_check_22:  #487 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getItemCategories', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_22 is None and _coconut_match_left_out_22)  #487 (line in Coconut source)




if TYPE_CHECKING:  #501 (line in Coconut source)
    @_coconut_tco  #501 (line in Coconut source)
    def getItemRights(item: Item) -> Maybe[str]:  #501 (line in Coconut source)
        """
    getItemRights :: ItemGetter Text
    """  #501 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_23() -> None:  #501 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #501 (line in Coconut source)
                pass  #501 (line in Coconut source)
            else:  #501 (line in Coconut source)
                _coconut.match_must_be_total(item)  #501 (line in Coconut source)
        _coconut_case_fields_92 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #506 (line in Coconut source)
        _coconut_case_fields_93 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #507 (line in Coconut source)
        _coconut_case_fields_94 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #508 (line in Coconut source)
        _coconut_case_fields_95 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #509 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #506 (line in Coconut source)
            entry = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #506 (line in Coconut source)
            return entry.entryRights.__fmap__(contentToStr)  #506 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #507 (line in Coconut source)
            return nothing  #507 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #508 (line in Coconut source)
            i = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #508 (line in Coconut source)
            return _dublin_core(DC_Rights(), i.itemDC)  #508 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #509 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #509 (line in Coconut source)
            return _child_text("rights", element)  #509 (line in Coconut source)


        raise _coconut.NotImplementedError  #501 (line in Coconut source)
else:  #501 (line in Coconut source)
    @_coconut_tco  #501 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'Item', "return": 'Maybe[str]'})  #501 (line in Coconut source)
    def getItemRights(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #501 (line in Coconut source)
        """
    getItemRights :: ItemGetter Text
    """  #501 (line in Coconut source)

        _coconut_match_check_23 = False  # type: _coconut.bool  #501 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #501 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #501 (line in Coconut source)
        if not _coconut_match_check_23:  #506 (line in Coconut source)
            if _coconut_match_args_len == 1:  #506 (line in Coconut source)
                _coconut_match_temp_184 = _coconut_match_args[0]  #506 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_184, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #506 (line in Coconut source)
                    _coconut_match_temp_185 = _coconut_match_fields(_coconut_match_temp_184, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #506 (line in Coconut source)
                    if _coconut_match_temp_185 is not None:  #506 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_185[0]  #506 (line in Coconut source)
                        if not _coconut_match_kwargs:  #506 (line in Coconut source)
                            _coconut_match_check_23 = True  #506 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_185 is None:  #506 (line in Coconut source)
                        _coconut_match_check_23 = None  #506 (line in Coconut source)
                        _coconut_match_left_out_23 = (_coconut_match_temp_184, AtomItem, 'AtomItem', 1, ())  #506 (line in Coconut source)
            if _coconut_match_check_23:  #506 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #506 (line in Coconut source)

                return _coconut_tail_call_of(entry.entryRights.__fmap__)(contentToStr)  #506 (line in Coconut source)

        if not _coconut_match_check_23:  #507 (line in Coconut source)
            if _coconut_match_args_len == 1:  #507 (line in Coconut source)
                _coconut_match_temp_186 = _coconut_match_args[0]  #507 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_186, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #507 (line in Coconut source)
                    _coconut_match_temp_187 = _coconut_match_fields(_coconut_match_temp_186, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #507 (line in Coconut source)
                    if _coconut_match_temp_187 is not None:  #507 (line in Coconut source)
                        if not _coconut_match_kwargs:  #507 (line in Coconut source)
                            _coconut_match_check_23 = True  #507 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_187 is None:  #507 (line in Coconut source)
                        _coconut_match_check_23 = None  #507 (line in Coconut source)
                        _coconut_match_left_out_23 = (_coconut_match_temp_186, RSSItem, 'RSSItem', 1, ())  #507 (line in Coconut source)
            if _coconut_match_check_23:  #507 (line in Coconut source)

                return nothing  #507 (line in Coconut source)

        if not _coconut_match_check_23:  #508 (line in Coconut source)
            if _coconut_match_args_len == 1:  #508 (line in Coconut source)
                _coconut_match_temp_188 = _coconut_match_args[0]  #508 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_188, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #508 (line in Coconut source)
                    _coconut_match_temp_189 = _coconut_match_fields(_coconut_match_temp_188, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #508 (line in Coconut source)
                    if _coconut_match_temp_189 is not None:  #508 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_189[0]  #508 (line in Coconut source)
                        if not _coconut_match_kwargs:  #508 (line in Coconut source)
                            _coconut_match_check_23 = True  #508 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_189 is None:  #508 (line in Coconut source)
                        _coconut_match_check_23 = None  #508 (line in Coconut source)
                        _coconut_match_left_out_23 = (_coconut_match_temp_188, RSS1Item, 'RSS1Item', 1, ())  #508 (line in Coconut source)
            if _coconut_match_check_23:  #508 (line in Coconut source)
                i = _coconut_match_set_name_i  #508 (line in Coconut source)

                return _coconut_tail_call_of(_dublin_core)(DC_Rights(), i.itemDC)  #508 (line in Coconut source)

        if not _coconut_match_check_23:  #509 (line in Coconut source)
            if _coconut_match_args_len == 1:  #509 (line in Coconut source)
                _coconut_match_temp_190 = _coconut_match_args[0]  #509 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_190, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #509 (line in Coconut source)
                    _coconut_match_temp_191 = _coconut_match_fields(_coconut_match_temp_190, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #509 (line in Coconut source)
                    if _coconut_match_temp_191 is not None:  #509 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_191[0]  #509 (line in Coconut source)
                        if not _coconut_match_kwargs:  #509 (line in Coconut source)
                            _coconut_match_check_23 = True  #509 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_191 is None:  #509 (line in Coconut source)
                        _coconut_match_check_23 = None  #509 (line in Coconut source)
                        _coconut_match_left_out_23 = (_coconut_match_temp_190, XMLItem, 'XMLItem', 1, ())  #509 (line in Coconut source)
            if _coconut_match_check_23:  #509 (line in Coconut source)
                element = _coconut_match_set_name_element  #509 (line in Coconut source)

                return _coconut_tail_call_of(_child_text)("rights", element)  #509 (line in Coconut source)



        if not _coconut_match_check_23:  #501 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getItemRights', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_23 is None and _coconut_match_left_out_23)  #501 (line in Coconut source)




if TYPE_CHECKING:  #512 (line in Coconut source)
    @_coconut_tco  #512 (line in Coconut source)
    def getItemContent(item: Item) -> Maybe[str]:  #512 (line in Coconut source)
        """
    getItemContent :: ItemGetter Text
    -- all of the item, where there's more than its description
    """  #512 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_24() -> None:  #512 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #512 (line in Coconut source)
                pass  #512 (line in Coconut source)
            else:  #512 (line in Coconut source)
                _coconut.match_must_be_total(item)  #512 (line in Coconut source)
        _coconut_case_fields_96 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #518 (line in Coconut source)
        _coconut_case_fields_97 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #519 (line in Coconut source)
        _coconut_case_fields_98 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #520 (line in Coconut source)
        _coconut_case_fields_99 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #524 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #518 (line in Coconut source)
            entry = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #518 (line in Coconut source)
            return entry.entryContent.__fmap__(_entry_text)  #518 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #519 (line in Coconut source)
            _coconut_case_i_16 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #519 (line in Coconut source)
            return _coconut_case_i_16.rssItemContent  #519 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #520 (line in Coconut source)
            _coconut_case_i_17 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #520 (line in Coconut source)
            return listToMaybe([  #520 (line in Coconut source)
                allText(element) for element in _coconut_case_i_17.itemOther  #521 (line in Coconut source)
                if element.elementName == conName("encoded")])  #522 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #524 (line in Coconut source)
            _coconut_case_element_0 = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #524 (line in Coconut source)
            return _anywhere("content", "content", _coconut_case_element_0)  #524 (line in Coconut source)


        raise _coconut.NotImplementedError  #512 (line in Coconut source)
else:  #512 (line in Coconut source)
    @_coconut_tco  #512 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'Item', "return": 'Maybe[str]'})  #512 (line in Coconut source)
    def getItemContent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #512 (line in Coconut source)
        """
    getItemContent :: ItemGetter Text
    -- all of the item, where there's more than its description
    """  #512 (line in Coconut source)

        _coconut_match_check_24 = False  # type: _coconut.bool  #512 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #512 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #512 (line in Coconut source)
        if not _coconut_match_check_24:  #518 (line in Coconut source)
            if _coconut_match_args_len == 1:  #518 (line in Coconut source)
                _coconut_match_temp_192 = _coconut_match_args[0]  #518 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_192, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #518 (line in Coconut source)
                    _coconut_match_temp_193 = _coconut_match_fields(_coconut_match_temp_192, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #518 (line in Coconut source)
                    if _coconut_match_temp_193 is not None:  #518 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_193[0]  #518 (line in Coconut source)
                        if not _coconut_match_kwargs:  #518 (line in Coconut source)
                            _coconut_match_check_24 = True  #518 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_193 is None:  #518 (line in Coconut source)
                        _coconut_match_check_24 = None  #518 (line in Coconut source)
                        _coconut_match_left_out_24 = (_coconut_match_temp_192, AtomItem, 'AtomItem', 1, ())  #518 (line in Coconut source)
            if _coconut_match_check_24:  #518 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #518 (line in Coconut source)

                return _coconut_tail_call_of(entry.entryContent.__fmap__)(_entry_text)  #518 (line in Coconut source)

        if not _coconut_match_check_24:  #519 (line in Coconut source)
            if _coconut_match_args_len == 1:  #519 (line in Coconut source)
                _coconut_match_temp_194 = _coconut_match_args[0]  #519 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_194, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #519 (line in Coconut source)
                    _coconut_match_temp_195 = _coconut_match_fields(_coconut_match_temp_194, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #519 (line in Coconut source)
                    if _coconut_match_temp_195 is not None:  #519 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_195[0]  #519 (line in Coconut source)
                        if not _coconut_match_kwargs:  #519 (line in Coconut source)
                            _coconut_match_check_24 = True  #519 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_195 is None:  #519 (line in Coconut source)
                        _coconut_match_check_24 = None  #519 (line in Coconut source)
                        _coconut_match_left_out_24 = (_coconut_match_temp_194, RSSItem, 'RSSItem', 1, ())  #519 (line in Coconut source)
            if _coconut_match_check_24:  #519 (line in Coconut source)
                i = _coconut_match_set_name_i  #519 (line in Coconut source)

                return i.rssItemContent  #519 (line in Coconut source)

        if not _coconut_match_check_24:  #520 (line in Coconut source)
            if _coconut_match_args_len == 1:  #520 (line in Coconut source)
                _coconut_match_temp_196 = _coconut_match_args[0]  #520 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_196, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #520 (line in Coconut source)
                    _coconut_match_temp_197 = _coconut_match_fields(_coconut_match_temp_196, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #520 (line in Coconut source)
                    if _coconut_match_temp_197 is not None:  #520 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_197[0]  #520 (line in Coconut source)
                        if not _coconut_match_kwargs:  #520 (line in Coconut source)
                            _coconut_match_check_24 = True  #520 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_197 is None:  #520 (line in Coconut source)
                        _coconut_match_check_24 = None  #520 (line in Coconut source)
                        _coconut_match_left_out_24 = (_coconut_match_temp_196, RSS1Item, 'RSS1Item', 1, ())  #520 (line in Coconut source)
            if _coconut_match_check_24:  #520 (line in Coconut source)
                i = _coconut_match_set_name_i  #520 (line in Coconut source)

                return _coconut_tail_call_of(listToMaybe)([  #520 (line in Coconut source)
                    allText(element) for element in i.itemOther  #521 (line in Coconut source)
                    if element.elementName == conName("encoded")])  #522 (line in Coconut source)

        if not _coconut_match_check_24:  #524 (line in Coconut source)
            if _coconut_match_args_len == 1:  #524 (line in Coconut source)
                _coconut_match_temp_198 = _coconut_match_args[0]  #524 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_198, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #524 (line in Coconut source)
                    _coconut_match_temp_199 = _coconut_match_fields(_coconut_match_temp_198, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #524 (line in Coconut source)
                    if _coconut_match_temp_199 is not None:  #524 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_199[0]  #524 (line in Coconut source)
                        if not _coconut_match_kwargs:  #524 (line in Coconut source)
                            _coconut_match_check_24 = True  #524 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_199 is None:  #524 (line in Coconut source)
                        _coconut_match_check_24 = None  #524 (line in Coconut source)
                        _coconut_match_left_out_24 = (_coconut_match_temp_198, XMLItem, 'XMLItem', 1, ())  #524 (line in Coconut source)
            if _coconut_match_check_24:  #524 (line in Coconut source)
                element = _coconut_match_set_name_element  #524 (line in Coconut source)

                return _coconut_tail_call_of(_anywhere)("content", "content", element)  #524 (line in Coconut source)



        if not _coconut_match_check_24:  #512 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getItemContent', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_24 is None and _coconut_match_left_out_24)  #512 (line in Coconut source)




if TYPE_CHECKING:  #527 (line in Coconut source)
    @_coconut_tco  #527 (line in Coconut source)
    def getItemDescription(item: Item) -> Maybe[str]:  #527 (line in Coconut source)
        """
    getItemDescription :: ItemGetter Text
    """  #527 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_25() -> None:  #527 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #527 (line in Coconut source)
                pass  #527 (line in Coconut source)
            else:  #527 (line in Coconut source)
                _coconut.match_must_be_total(item)  #527 (line in Coconut source)
        _coconut_case_fields_100 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #532 (line in Coconut source)
        _coconut_case_fields_101 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #533 (line in Coconut source)
        _coconut_case_fields_102 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #534 (line in Coconut source)
        _coconut_case_fields_103 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #535 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #532 (line in Coconut source)
            entry = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #532 (line in Coconut source)
            return entry.entrySummary.__fmap__(contentToStr)  #532 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #533 (line in Coconut source)
            _coconut_case_i_18 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #533 (line in Coconut source)
            return _coconut_case_i_18.rssItemDescription  #533 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #534 (line in Coconut source)
            _coconut_case_i_19 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #534 (line in Coconut source)
            return _coconut_case_i_19.itemDesc  #534 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #535 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #535 (line in Coconut source)
            return _anywhere("description", "summary", element)  #535 (line in Coconut source)


        #: getItemSummary :: ItemGetter Text
        raise _coconut.NotImplementedError  #527 (line in Coconut source)
else:  #527 (line in Coconut source)
    @_coconut_tco  #527 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'Item', "return": 'Maybe[str]'})  #527 (line in Coconut source)
    def getItemDescription(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #527 (line in Coconut source)
        """
    getItemDescription :: ItemGetter Text
    """  #527 (line in Coconut source)

        _coconut_match_check_25 = False  # type: _coconut.bool  #527 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #527 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #527 (line in Coconut source)
        if not _coconut_match_check_25:  #532 (line in Coconut source)
            if _coconut_match_args_len == 1:  #532 (line in Coconut source)
                _coconut_match_temp_200 = _coconut_match_args[0]  #532 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_200, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #532 (line in Coconut source)
                    _coconut_match_temp_201 = _coconut_match_fields(_coconut_match_temp_200, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #532 (line in Coconut source)
                    if _coconut_match_temp_201 is not None:  #532 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_201[0]  #532 (line in Coconut source)
                        if not _coconut_match_kwargs:  #532 (line in Coconut source)
                            _coconut_match_check_25 = True  #532 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_201 is None:  #532 (line in Coconut source)
                        _coconut_match_check_25 = None  #532 (line in Coconut source)
                        _coconut_match_left_out_25 = (_coconut_match_temp_200, AtomItem, 'AtomItem', 1, ())  #532 (line in Coconut source)
            if _coconut_match_check_25:  #532 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #532 (line in Coconut source)

                return _coconut_tail_call_of(entry.entrySummary.__fmap__)(contentToStr)  #532 (line in Coconut source)

        if not _coconut_match_check_25:  #533 (line in Coconut source)
            if _coconut_match_args_len == 1:  #533 (line in Coconut source)
                _coconut_match_temp_202 = _coconut_match_args[0]  #533 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_202, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #533 (line in Coconut source)
                    _coconut_match_temp_203 = _coconut_match_fields(_coconut_match_temp_202, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #533 (line in Coconut source)
                    if _coconut_match_temp_203 is not None:  #533 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_203[0]  #533 (line in Coconut source)
                        if not _coconut_match_kwargs:  #533 (line in Coconut source)
                            _coconut_match_check_25 = True  #533 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_203 is None:  #533 (line in Coconut source)
                        _coconut_match_check_25 = None  #533 (line in Coconut source)
                        _coconut_match_left_out_25 = (_coconut_match_temp_202, RSSItem, 'RSSItem', 1, ())  #533 (line in Coconut source)
            if _coconut_match_check_25:  #533 (line in Coconut source)
                i = _coconut_match_set_name_i  #533 (line in Coconut source)

                return i.rssItemDescription  #533 (line in Coconut source)

        if not _coconut_match_check_25:  #534 (line in Coconut source)
            if _coconut_match_args_len == 1:  #534 (line in Coconut source)
                _coconut_match_temp_204 = _coconut_match_args[0]  #534 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_204, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #534 (line in Coconut source)
                    _coconut_match_temp_205 = _coconut_match_fields(_coconut_match_temp_204, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #534 (line in Coconut source)
                    if _coconut_match_temp_205 is not None:  #534 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_205[0]  #534 (line in Coconut source)
                        if not _coconut_match_kwargs:  #534 (line in Coconut source)
                            _coconut_match_check_25 = True  #534 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_205 is None:  #534 (line in Coconut source)
                        _coconut_match_check_25 = None  #534 (line in Coconut source)
                        _coconut_match_left_out_25 = (_coconut_match_temp_204, RSS1Item, 'RSS1Item', 1, ())  #534 (line in Coconut source)
            if _coconut_match_check_25:  #534 (line in Coconut source)
                i = _coconut_match_set_name_i  #534 (line in Coconut source)

                return i.itemDesc  #534 (line in Coconut source)

        if not _coconut_match_check_25:  #535 (line in Coconut source)
            if _coconut_match_args_len == 1:  #535 (line in Coconut source)
                _coconut_match_temp_206 = _coconut_match_args[0]  #535 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_206, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #535 (line in Coconut source)
                    _coconut_match_temp_207 = _coconut_match_fields(_coconut_match_temp_206, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #535 (line in Coconut source)
                    if _coconut_match_temp_207 is not None:  #535 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_207[0]  #535 (line in Coconut source)
                        if not _coconut_match_kwargs:  #535 (line in Coconut source)
                            _coconut_match_check_25 = True  #535 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_207 is None:  #535 (line in Coconut source)
                        _coconut_match_check_25 = None  #535 (line in Coconut source)
                        _coconut_match_left_out_25 = (_coconut_match_temp_206, XMLItem, 'XMLItem', 1, ())  #535 (line in Coconut source)
            if _coconut_match_check_25:  #535 (line in Coconut source)
                element = _coconut_match_set_name_element  #535 (line in Coconut source)

                return _coconut_tail_call_of(_anywhere)("description", "summary", element)  #535 (line in Coconut source)




        if not _coconut_match_check_25:  #527 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getItemDescription', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_25 is None and _coconut_match_left_out_25)  #527 (line in Coconut source)




getItemSummary: _coconut.typing.Callable[[Item], Maybe[str]] = getItemDescription  #539 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #539 (line in Coconut source)


__all__ = [  #542 (line in Coconut source)
    "feedItems",  #543 (line in Coconut source)
    "FeedGetter",  #544 (line in Coconut source)
    "getFeedItems",  #545 (line in Coconut source)
    "getFeedAuthor",  #546 (line in Coconut source)
    "getFeedTitle",  #547 (line in Coconut source)
    "getFeedHome",  #548 (line in Coconut source)
    "getFeedHTML",  #549 (line in Coconut source)
    "getFeedDescription",  #550 (line in Coconut source)
    "getFeedPubDate",  #551 (line in Coconut source)
    "getFeedLastUpdate",  #552 (line in Coconut source)
    "getFeedDate",  #553 (line in Coconut source)
    "getFeedLogoLink",  #554 (line in Coconut source)
    "getFeedLanguage",  #555 (line in Coconut source)
    "getFeedCategories",  #556 (line in Coconut source)
    "getFeedGenerator",  #557 (line in Coconut source)
    "ItemGetter",  #558 (line in Coconut source)
    "getItemTitle",  #559 (line in Coconut source)
    "getItemLink",  #560 (line in Coconut source)
    "getItemPublishDate",  #561 (line in Coconut source)
    "getItemPublishDateString",  #562 (line in Coconut source)
    "getItemDate",  #563 (line in Coconut source)
    "getItemAuthor",  #564 (line in Coconut source)
    "getItemCommentLink",  #565 (line in Coconut source)
    "getItemEnclosure",  #566 (line in Coconut source)
    "getItemFeedLink",  #567 (line in Coconut source)
    "getItemId",  #568 (line in Coconut source)
    "getItemCategories",  #569 (line in Coconut source)
    "getItemRights",  #570 (line in Coconut source)
    "getItemContent",  #571 (line in Coconut source)
    "getItemSummary",  #572 (line in Coconut source)
    "getItemDescription",  #573 (line in Coconut source)
    "contentToStr",  #574 (line in Coconut source)
    "parseFeedDate"]  #575 (line in Coconut source)
