#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfd2e5c98

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/RSS/Syntax.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.RSS.Syntax (the feed package): what's in an RSS 2.0 feed.

    feed = nullRSS("Notes", "https://example.com/")
    channel = feed.rssChannel._replace(rssItems=[
        RSSItem(rssItemTitle=Just("One"), rssItemLink=Just("https://example.com/1")),
    ])
    textRSS(feed._replace(rssChannel=channel))  # Just('<?xml version="1.0" ...')

textRSS is in Text.RSS.Export, and elementToRSS, which reads a feed, in .Import; for any
kind of feed, see Text.Feed.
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



from prelude.base.feeds import Attr  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Data.XML.Types import Element  #16 (line in Coconut source)

#: type URLString = Text
if TYPE_CHECKING:  #19 (line in Coconut source)
    URLString = _coconut.TypeAliasType("URLString", 'str')  # type: _coconut.typing.TypeAlias  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    URLString = _coconut_type_alias('URLString', 'str', _coconut.globals())  #19 (line in Coconut source)

#: type DateString = Text
if TYPE_CHECKING:  #21 (line in Coconut source)
    DateString = _coconut.TypeAliasType("DateString", 'str')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    DateString = _coconut_type_alias('DateString', 'str', _coconut.globals())  #21 (line in Coconut source)



class RSS(_coconut.NamedTuple("RSS", [("rssVersion", 'str'), ("rssAttrs", '_coconut.typing.Sequence[Attr]'), ("rssChannel", 'RSSChannel'), ("rssOther", '_coconut.typing.Sequence[Element]')])):  #24 (line in Coconut source)
    """
    data RSS = RSS {
        rssVersion :: Text,
        rssAttrs :: [Attr],
        rssChannel :: RSSChannel,
        rssOther :: [Element]
    }
    """  #37 (line in Coconut source)


    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('rssVersion', 'rssAttrs', 'rssChannel', 'rssOther')  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        rssVersion: str  #24 (line in Coconut source)
        rssAttrs: _coconut.typing.Sequence[Attr]  #24 (line in Coconut source)
        rssChannel: RSSChannel  #24 (line in Coconut source)
        rssOther: _coconut.typing.Sequence[Element]  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rssVersion, rssAttrs, rssChannel, rssOther,) = _coconut.data_field_getters(4)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
    def __new__(cls,  #24 (line in Coconut source)
        rssVersion: str,  #25 (line in Coconut source)
        rssAttrs: _coconut.typing.Sequence[Attr],  #26 (line in Coconut source)
        rssChannel: RSSChannel,  #27 (line in Coconut source)
        rssOther: _coconut.typing.Sequence[Element]=()):  #28 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rssVersion, rssAttrs, rssChannel, rssOther))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #24 (line in Coconut source)
        _field_defaults = {"rssOther": __new__.__defaults__[0]}  #24 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rssVersion', 'rssAttrs', 'rssChannel', 'rssOther'))  #24 (line in Coconut source)

class RSSChannel(_coconut.NamedTuple("RSSChannel", [("rssTitle", 'str'), ("rssLink", 'str'), ("rssDescription", 'str'), ("rssItems", '_coconut.typing.Sequence[RSSItem]'), ("rssLanguage", 'Maybe[str]'), ("rssCopyright", 'Maybe[str]'), ("rssEditor", 'Maybe[str]'), ("rssWebMaster", 'Maybe[str]'), ("rssPubDate", 'Maybe[str]'), ("rssLastUpdate", 'Maybe[str]'), ("rssCategories", '_coconut.typing.Sequence[RSSCategory]'), ("rssGenerator", 'Maybe[str]'), ("rssDocs", 'Maybe[str]'), ("rssCloud", 'Maybe[RSSCloud]'), ("rssTTL", 'Maybe[int]'), ("rssImage", 'Maybe[RSSImage]'), ("rssRating", 'Maybe[str]'), ("rssTextInput", 'Maybe[RSSTextInput]'), ("rssSkipHours", 'Maybe[_coconut.typing.Sequence[int]]'), ("rssSkipDays", 'Maybe[_coconut.typing.Sequence[str]]'), ("rssChannelOther", '_coconut.typing.Sequence[Element]')])):  #40 (line in Coconut source)
    """
    data RSSChannel = RSSChannel {
        rssTitle :: Text,
        rssLink :: URLString,
        rssDescription :: Text,
        rssItems :: [RSSItem],
        rssLanguage :: Maybe Text,
        rssCopyright :: Maybe Text,
        rssEditor :: Maybe Text,
        rssWebMaster :: Maybe Text,
        rssPubDate :: Maybe DateString,  -- as RFC 822 has it
        rssLastUpdate :: Maybe DateString,  -- as RFC 822 has it
        rssCategories :: [RSSCategory],
        rssGenerator :: Maybe Text,
        rssDocs :: Maybe URLString,
        rssCloud :: Maybe RSSCloud,
        rssTTL :: Maybe Integer,
        rssImage :: Maybe RSSImage,
        rssRating :: Maybe Text,
        rssTextInput :: Maybe RSSTextInput,
        rssSkipHours :: Maybe [Integer],
        rssSkipDays :: Maybe [Text],
        rssChannelOther :: [Element]
    }
    """  #87 (line in Coconut source)


    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('rssTitle', 'rssLink', 'rssDescription', 'rssItems', 'rssLanguage', 'rssCopyright', 'rssEditor', 'rssWebMaster', 'rssPubDate', 'rssLastUpdate', 'rssCategories', 'rssGenerator', 'rssDocs', 'rssCloud', 'rssTTL', 'rssImage', 'rssRating', 'rssTextInput', 'rssSkipHours', 'rssSkipDays', 'rssChannelOther')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        rssTitle: str  #40 (line in Coconut source)
        rssLink: str  #40 (line in Coconut source)
        rssDescription: str  #40 (line in Coconut source)
        rssItems: _coconut.typing.Sequence[RSSItem]  #40 (line in Coconut source)
        rssLanguage: Maybe[str]  #40 (line in Coconut source)
        rssCopyright: Maybe[str]  #40 (line in Coconut source)
        rssEditor: Maybe[str]  #40 (line in Coconut source)
        rssWebMaster: Maybe[str]  #40 (line in Coconut source)
        rssPubDate: Maybe[str]  #40 (line in Coconut source)
        rssLastUpdate: Maybe[str]  #40 (line in Coconut source)
        rssCategories: _coconut.typing.Sequence[RSSCategory]  #40 (line in Coconut source)
        rssGenerator: Maybe[str]  #40 (line in Coconut source)
        rssDocs: Maybe[str]  #40 (line in Coconut source)
        rssCloud: Maybe[RSSCloud]  #40 (line in Coconut source)
        rssTTL: Maybe[int]  #40 (line in Coconut source)
        rssImage: Maybe[RSSImage]  #40 (line in Coconut source)
        rssRating: Maybe[str]  #40 (line in Coconut source)
        rssTextInput: Maybe[RSSTextInput]  #40 (line in Coconut source)
        rssSkipHours: Maybe[_coconut.typing.Sequence[int]]  #40 (line in Coconut source)
        rssSkipDays: Maybe[_coconut.typing.Sequence[str]]  #40 (line in Coconut source)
        rssChannelOther: _coconut.typing.Sequence[Element]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rssTitle, rssLink, rssDescription, rssItems, rssLanguage, rssCopyright, rssEditor, rssWebMaster, rssPubDate, rssLastUpdate, rssCategories, rssGenerator, rssDocs, rssCloud, rssTTL, rssImage, rssRating, rssTextInput, rssSkipHours, rssSkipDays, rssChannelOther,) = _coconut.data_field_getters(21)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    def __new__(cls,  #40 (line in Coconut source)
        rssTitle: str,  #41 (line in Coconut source)
        rssLink: str,  #42 (line in Coconut source)
        rssDescription: str,  #43 (line in Coconut source)
        rssItems: _coconut.typing.Sequence[RSSItem]=(),  #44 (line in Coconut source)
        rssLanguage: Maybe[str]=nothing,  #45 (line in Coconut source)
        rssCopyright: Maybe[str]=nothing,  #46 (line in Coconut source)
        rssEditor: Maybe[str]=nothing,  #47 (line in Coconut source)
        rssWebMaster: Maybe[str]=nothing,  #48 (line in Coconut source)
        rssPubDate: Maybe[str]=nothing,  #49 (line in Coconut source)
        rssLastUpdate: Maybe[str]=nothing,  #50 (line in Coconut source)
        rssCategories: _coconut.typing.Sequence[RSSCategory]=(),  #51 (line in Coconut source)
        rssGenerator: Maybe[str]=nothing,  #52 (line in Coconut source)
        rssDocs: Maybe[str]=nothing,  #53 (line in Coconut source)
        rssCloud: Maybe[RSSCloud]=nothing,  #54 (line in Coconut source)
        rssTTL: Maybe[int]=nothing,  #55 (line in Coconut source)
        rssImage: Maybe[RSSImage]=nothing,  #56 (line in Coconut source)
        rssRating: Maybe[str]=nothing,  #57 (line in Coconut source)
        rssTextInput: Maybe[RSSTextInput]=nothing,  #58 (line in Coconut source)
        rssSkipHours: Maybe[_coconut.typing.Sequence[int]]=nothing,  #59 (line in Coconut source)
        rssSkipDays: Maybe[_coconut.typing.Sequence[str]]=nothing,  #60 (line in Coconut source)
        rssChannelOther: _coconut.typing.Sequence[Element]=()):  #61 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rssTitle, rssLink, rssDescription, rssItems, rssLanguage, rssCopyright, rssEditor, rssWebMaster, rssPubDate, rssLastUpdate, rssCategories, rssGenerator, rssDocs, rssCloud, rssTTL, rssImage, rssRating, rssTextInput, rssSkipHours, rssSkipDays, rssChannelOther))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1], 5: __new__.__defaults__[2], 6: __new__.__defaults__[3], 7: __new__.__defaults__[4], 8: __new__.__defaults__[5], 9: __new__.__defaults__[6], 10: __new__.__defaults__[7], 11: __new__.__defaults__[8], 12: __new__.__defaults__[9], 13: __new__.__defaults__[10], 14: __new__.__defaults__[11], 15: __new__.__defaults__[12], 16: __new__.__defaults__[13], 17: __new__.__defaults__[14], 18: __new__.__defaults__[15], 19: __new__.__defaults__[16], 20: __new__.__defaults__[17]}  #40 (line in Coconut source)
        _field_defaults = {"rssItems": __new__.__defaults__[0], "rssLanguage": __new__.__defaults__[1], "rssCopyright": __new__.__defaults__[2], "rssEditor": __new__.__defaults__[3], "rssWebMaster": __new__.__defaults__[4], "rssPubDate": __new__.__defaults__[5], "rssLastUpdate": __new__.__defaults__[6], "rssCategories": __new__.__defaults__[7], "rssGenerator": __new__.__defaults__[8], "rssDocs": __new__.__defaults__[9], "rssCloud": __new__.__defaults__[10], "rssTTL": __new__.__defaults__[11], "rssImage": __new__.__defaults__[12], "rssRating": __new__.__defaults__[13], "rssTextInput": __new__.__defaults__[14], "rssSkipHours": __new__.__defaults__[15], "rssSkipDays": __new__.__defaults__[16], "rssChannelOther": __new__.__defaults__[17]}  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rssTitle', 'rssLink', 'rssDescription', 'rssItems', 'rssLanguage', 'rssCopyright', 'rssEditor', 'rssWebMaster', 'rssPubDate', 'rssLastUpdate', 'rssCategories', 'rssGenerator', 'rssDocs', 'rssCloud', 'rssTTL', 'rssImage', 'rssRating', 'rssTextInput', 'rssSkipHours', 'rssSkipDays', 'rssChannelOther'))  #40 (line in Coconut source)

class RSSItem(_coconut.NamedTuple("RSSItem", [("rssItemTitle", 'Maybe[str]'), ("rssItemLink", 'Maybe[str]'), ("rssItemDescription", 'Maybe[str]'), ("rssItemAuthor", 'Maybe[str]'), ("rssItemCategories", '_coconut.typing.Sequence[RSSCategory]'), ("rssItemComments", 'Maybe[str]'), ("rssItemContent", 'Maybe[str]'), ("rssItemEnclosure", 'Maybe[RSSEnclosure]'), ("rssItemGuid", 'Maybe[RSSGuid]'), ("rssItemPubDate", 'Maybe[str]'), ("rssItemSource", 'Maybe[RSSSource]'), ("rssItemAttrs", '_coconut.typing.Sequence[Attr]'), ("rssItemOther", '_coconut.typing.Sequence[Element]')])):  #90 (line in Coconut source)
    """
    data RSSItem = RSSItem {
        rssItemTitle :: Maybe Text,
        rssItemLink :: Maybe URLString,
        rssItemDescription :: Maybe Text,  -- there has to be this or a title
        rssItemAuthor :: Maybe Text,
        rssItemCategories :: [RSSCategory],
        rssItemComments :: Maybe URLString,
        rssItemContent :: Maybe Text,
        rssItemEnclosure :: Maybe RSSEnclosure,
        rssItemGuid :: Maybe RSSGuid,
        rssItemPubDate :: Maybe DateString,
        rssItemSource :: Maybe RSSSource,
        rssItemAttrs :: [Attr],
        rssItemOther :: [Element]
    }
    """  #121 (line in Coconut source)


    __slots__ = ()  #90 (line in Coconut source)
    _coconut_is_data = True  #90 (line in Coconut source)
    __match_args__ = ('rssItemTitle', 'rssItemLink', 'rssItemDescription', 'rssItemAuthor', 'rssItemCategories', 'rssItemComments', 'rssItemContent', 'rssItemEnclosure', 'rssItemGuid', 'rssItemPubDate', 'rssItemSource', 'rssItemAttrs', 'rssItemOther')  #90 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #90 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #90 (line in Coconut source)
    def __eq__(self, other):  #90 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #90 (line in Coconut source)
    def __hash__(self):  #90 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        rssItemTitle: Maybe[str]  #90 (line in Coconut source)
        rssItemLink: Maybe[str]  #90 (line in Coconut source)
        rssItemDescription: Maybe[str]  #90 (line in Coconut source)
        rssItemAuthor: Maybe[str]  #90 (line in Coconut source)
        rssItemCategories: _coconut.typing.Sequence[RSSCategory]  #90 (line in Coconut source)
        rssItemComments: Maybe[str]  #90 (line in Coconut source)
        rssItemContent: Maybe[str]  #90 (line in Coconut source)
        rssItemEnclosure: Maybe[RSSEnclosure]  #90 (line in Coconut source)
        rssItemGuid: Maybe[RSSGuid]  #90 (line in Coconut source)
        rssItemPubDate: Maybe[str]  #90 (line in Coconut source)
        rssItemSource: Maybe[RSSSource]  #90 (line in Coconut source)
        rssItemAttrs: _coconut.typing.Sequence[Attr]  #90 (line in Coconut source)
        rssItemOther: _coconut.typing.Sequence[Element]  #90 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #90 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #90 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #90 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #90 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #90 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rssItemTitle, rssItemLink, rssItemDescription, rssItemAuthor, rssItemCategories, rssItemComments, rssItemContent, rssItemEnclosure, rssItemGuid, rssItemPubDate, rssItemSource, rssItemAttrs, rssItemOther,) = _coconut.data_field_getters(13)  #90 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #90 (line in Coconut source)
    def __new__(cls,  #90 (line in Coconut source)
        rssItemTitle: Maybe[str]=nothing,  #91 (line in Coconut source)
        rssItemLink: Maybe[str]=nothing,  #92 (line in Coconut source)
        rssItemDescription: Maybe[str]=nothing,  #93 (line in Coconut source)
        rssItemAuthor: Maybe[str]=nothing,  #94 (line in Coconut source)
        rssItemCategories: _coconut.typing.Sequence[RSSCategory]=(),  #95 (line in Coconut source)
        rssItemComments: Maybe[str]=nothing,  #96 (line in Coconut source)
        rssItemContent: Maybe[str]=nothing,  #97 (line in Coconut source)
        rssItemEnclosure: Maybe[RSSEnclosure]=nothing,  #98 (line in Coconut source)
        rssItemGuid: Maybe[RSSGuid]=nothing,  #99 (line in Coconut source)
        rssItemPubDate: Maybe[str]=nothing,  #100 (line in Coconut source)
        rssItemSource: Maybe[RSSSource]=nothing,  #101 (line in Coconut source)
        rssItemAttrs: _coconut.typing.Sequence[Attr]=(),  #102 (line in Coconut source)
        rssItemOther: _coconut.typing.Sequence[Element]=()):  #103 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rssItemTitle, rssItemLink, rssItemDescription, rssItemAuthor, rssItemCategories, rssItemComments, rssItemContent, rssItemEnclosure, rssItemGuid, rssItemPubDate, rssItemSource, rssItemAttrs, rssItemOther))  #90 (line in Coconut source)
    if not TYPE_CHECKING:  #90 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12]}  #90 (line in Coconut source)
        _field_defaults = {"rssItemTitle": __new__.__defaults__[0], "rssItemLink": __new__.__defaults__[1], "rssItemDescription": __new__.__defaults__[2], "rssItemAuthor": __new__.__defaults__[3], "rssItemCategories": __new__.__defaults__[4], "rssItemComments": __new__.__defaults__[5], "rssItemContent": __new__.__defaults__[6], "rssItemEnclosure": __new__.__defaults__[7], "rssItemGuid": __new__.__defaults__[8], "rssItemPubDate": __new__.__defaults__[9], "rssItemSource": __new__.__defaults__[10], "rssItemAttrs": __new__.__defaults__[11], "rssItemOther": __new__.__defaults__[12]}  #90 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rssItemTitle', 'rssItemLink', 'rssItemDescription', 'rssItemAuthor', 'rssItemCategories', 'rssItemComments', 'rssItemContent', 'rssItemEnclosure', 'rssItemGuid', 'rssItemPubDate', 'rssItemSource', 'rssItemAttrs', 'rssItemOther'))  #90 (line in Coconut source)

class RSSSource(_coconut.NamedTuple("RSSSource", [("rssSourceURL", 'str'), ("rssSourceAttrs", '_coconut.typing.Sequence[Attr]'), ("rssSourceTitle", 'str')])):  #124 (line in Coconut source)
    """
    data RSSSource = RSSSource {
        rssSourceURL :: URLString,
        rssSourceAttrs :: [Attr],
        rssSourceTitle :: Text
    }
    """  #135 (line in Coconut source)


    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('rssSourceURL', 'rssSourceAttrs', 'rssSourceTitle')  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        rssSourceURL: str  #124 (line in Coconut source)
        rssSourceAttrs: _coconut.typing.Sequence[Attr]  #124 (line in Coconut source)
        rssSourceTitle: str  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rssSourceURL, rssSourceAttrs, rssSourceTitle,) = _coconut.data_field_getters(3)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)
    def __new__(cls,  #124 (line in Coconut source)
        rssSourceURL: str,  #125 (line in Coconut source)
        rssSourceAttrs: _coconut.typing.Sequence[Attr]=(),  #126 (line in Coconut source)
        rssSourceTitle: str=""):  #127 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rssSourceURL, rssSourceAttrs, rssSourceTitle))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1]}  #124 (line in Coconut source)
        _field_defaults = {"rssSourceAttrs": __new__.__defaults__[0], "rssSourceTitle": __new__.__defaults__[1]}  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rssSourceURL', 'rssSourceAttrs', 'rssSourceTitle'))  #124 (line in Coconut source)

class RSSEnclosure(_coconut.NamedTuple("RSSEnclosure", [("rssEnclosureURL", 'str'), ("rssEnclosureLength", 'Maybe[int]'), ("rssEnclosureType", 'str'), ("rssEnclosureAttrs", '_coconut.typing.Sequence[Attr]')])):  #138 (line in Coconut source)
    """
    data RSSEnclosure = RSSEnclosure {
        rssEnclosureURL :: URLString,
        rssEnclosureLength :: Maybe Integer,
        rssEnclosureType :: Text,
        rssEnclosureAttrs :: [Attr]
    }
    """  #151 (line in Coconut source)


    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('rssEnclosureURL', 'rssEnclosureLength', 'rssEnclosureType', 'rssEnclosureAttrs')  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        rssEnclosureURL: str  #138 (line in Coconut source)
        rssEnclosureLength: Maybe[int]  #138 (line in Coconut source)
        rssEnclosureType: str  #138 (line in Coconut source)
        rssEnclosureAttrs: _coconut.typing.Sequence[Attr]  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rssEnclosureURL, rssEnclosureLength, rssEnclosureType, rssEnclosureAttrs,) = _coconut.data_field_getters(4)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
    def __new__(cls,  #138 (line in Coconut source)
        rssEnclosureURL: str,  #139 (line in Coconut source)
        rssEnclosureLength: Maybe[int]=nothing,  #140 (line in Coconut source)
        rssEnclosureType: str="",  #141 (line in Coconut source)
        rssEnclosureAttrs: _coconut.typing.Sequence[Attr]=()):  #142 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rssEnclosureURL, rssEnclosureLength, rssEnclosureType, rssEnclosureAttrs))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #138 (line in Coconut source)
        _field_defaults = {"rssEnclosureLength": __new__.__defaults__[0], "rssEnclosureType": __new__.__defaults__[1], "rssEnclosureAttrs": __new__.__defaults__[2]}  #138 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rssEnclosureURL', 'rssEnclosureLength', 'rssEnclosureType', 'rssEnclosureAttrs'))  #138 (line in Coconut source)

class RSSCategory(_coconut.NamedTuple("RSSCategory", [("rssCategoryDomain", 'Maybe[str]'), ("rssCategoryAttrs", '_coconut.typing.Sequence[Attr]'), ("rssCategoryValue", 'str')])):  #154 (line in Coconut source)
    """
    data RSSCategory = RSSCategory {
        rssCategoryDomain :: Maybe Text,
        rssCategoryAttrs :: [Attr],
        rssCategoryValue :: Text
    }
    """  #165 (line in Coconut source)


    __slots__ = ()  #154 (line in Coconut source)
    _coconut_is_data = True  #154 (line in Coconut source)
    __match_args__ = ('rssCategoryDomain', 'rssCategoryAttrs', 'rssCategoryValue')  #154 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #154 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #154 (line in Coconut source)
    def __eq__(self, other):  #154 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #154 (line in Coconut source)
    def __hash__(self):  #154 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        rssCategoryDomain: Maybe[str]  #154 (line in Coconut source)
        rssCategoryAttrs: _coconut.typing.Sequence[Attr]  #154 (line in Coconut source)
        rssCategoryValue: str  #154 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #154 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #154 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #154 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #154 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #154 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rssCategoryDomain, rssCategoryAttrs, rssCategoryValue,) = _coconut.data_field_getters(3)  #154 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #154 (line in Coconut source)
    def __new__(cls,  #154 (line in Coconut source)
        rssCategoryDomain: Maybe[str]=nothing,  #155 (line in Coconut source)
        rssCategoryAttrs: _coconut.typing.Sequence[Attr]=(),  #156 (line in Coconut source)
        rssCategoryValue: str=""):  #157 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rssCategoryDomain, rssCategoryAttrs, rssCategoryValue))  #154 (line in Coconut source)
    if not TYPE_CHECKING:  #154 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #154 (line in Coconut source)
        _field_defaults = {"rssCategoryDomain": __new__.__defaults__[0], "rssCategoryAttrs": __new__.__defaults__[1], "rssCategoryValue": __new__.__defaults__[2]}  #154 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rssCategoryDomain', 'rssCategoryAttrs', 'rssCategoryValue'))  #154 (line in Coconut source)

class RSSGuid(_coconut.NamedTuple("RSSGuid", [("rssGuidPermanentURL", 'Maybe[bool]'), ("rssGuidAttrs", '_coconut.typing.Sequence[Attr]'), ("rssGuidValue", 'str')])):  #168 (line in Coconut source)
    """
    data RSSGuid = RSSGuid {
        rssGuidPermanentURL :: Maybe Bool,
        rssGuidAttrs :: [Attr],
        rssGuidValue :: Text
    }
    """  #179 (line in Coconut source)


    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('rssGuidPermanentURL', 'rssGuidAttrs', 'rssGuidValue')  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        rssGuidPermanentURL: Maybe[bool]  #168 (line in Coconut source)
        rssGuidAttrs: _coconut.typing.Sequence[Attr]  #168 (line in Coconut source)
        rssGuidValue: str  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rssGuidPermanentURL, rssGuidAttrs, rssGuidValue,) = _coconut.data_field_getters(3)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
    def __new__(cls,  #168 (line in Coconut source)
        rssGuidPermanentURL: Maybe[bool]=nothing,  #169 (line in Coconut source)
        rssGuidAttrs: _coconut.typing.Sequence[Attr]=(),  #170 (line in Coconut source)
        rssGuidValue: str=""):  #171 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rssGuidPermanentURL, rssGuidAttrs, rssGuidValue))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #168 (line in Coconut source)
        _field_defaults = {"rssGuidPermanentURL": __new__.__defaults__[0], "rssGuidAttrs": __new__.__defaults__[1], "rssGuidValue": __new__.__defaults__[2]}  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rssGuidPermanentURL', 'rssGuidAttrs', 'rssGuidValue'))  #168 (line in Coconut source)

class RSSImage(_coconut.NamedTuple("RSSImage", [("rssImageURL", 'str'), ("rssImageTitle", 'str'), ("rssImageLink", 'str'), ("rssImageWidth", 'Maybe[int]'), ("rssImageHeight", 'Maybe[int]'), ("rssImageDesc", 'Maybe[str]'), ("rssImageOther", '_coconut.typing.Sequence[Element]')])):  #182 (line in Coconut source)
    """
    data RSSImage = RSSImage {
        rssImageURL :: URLString,  -- the image itself
        rssImageTitle :: Text,
        rssImageLink :: URLString,  -- what the image links to
        rssImageWidth :: Maybe Integer,
        rssImageHeight :: Maybe Integer,
        rssImageDesc :: Maybe Text,
        rssImageOther :: [Element]
    }
    """  #201 (line in Coconut source)


    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('rssImageURL', 'rssImageTitle', 'rssImageLink', 'rssImageWidth', 'rssImageHeight', 'rssImageDesc', 'rssImageOther')  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        rssImageURL: str  #182 (line in Coconut source)
        rssImageTitle: str  #182 (line in Coconut source)
        rssImageLink: str  #182 (line in Coconut source)
        rssImageWidth: Maybe[int]  #182 (line in Coconut source)
        rssImageHeight: Maybe[int]  #182 (line in Coconut source)
        rssImageDesc: Maybe[str]  #182 (line in Coconut source)
        rssImageOther: _coconut.typing.Sequence[Element]  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rssImageURL, rssImageTitle, rssImageLink, rssImageWidth, rssImageHeight, rssImageDesc, rssImageOther,) = _coconut.data_field_getters(7)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)
    def __new__(cls,  #182 (line in Coconut source)
        rssImageURL: str,  #183 (line in Coconut source)
        rssImageTitle: str,  #184 (line in Coconut source)
        rssImageLink: str,  #185 (line in Coconut source)
        rssImageWidth: Maybe[int]=nothing,  #186 (line in Coconut source)
        rssImageHeight: Maybe[int]=nothing,  #187 (line in Coconut source)
        rssImageDesc: Maybe[str]=nothing,  #188 (line in Coconut source)
        rssImageOther: _coconut.typing.Sequence[Element]=()):  #189 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rssImageURL, rssImageTitle, rssImageLink, rssImageWidth, rssImageHeight, rssImageDesc, rssImageOther))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1], 5: __new__.__defaults__[2], 6: __new__.__defaults__[3]}  #182 (line in Coconut source)
        _field_defaults = {"rssImageWidth": __new__.__defaults__[0], "rssImageHeight": __new__.__defaults__[1], "rssImageDesc": __new__.__defaults__[2], "rssImageOther": __new__.__defaults__[3]}  #182 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rssImageURL', 'rssImageTitle', 'rssImageLink', 'rssImageWidth', 'rssImageHeight', 'rssImageDesc', 'rssImageOther'))  #182 (line in Coconut source)

class RSSCloud(_coconut.NamedTuple("RSSCloud", [("rssCloudDomain", 'Maybe[str]'), ("rssCloudPort", 'Maybe[str]'), ("rssCloudPath", 'Maybe[str]'), ("rssCloudRegisterProcedure", 'Maybe[str]'), ("rssCloudProtocol", 'Maybe[str]'), ("rssCloudAttrs", '_coconut.typing.Sequence[Attr]')])):  #204 (line in Coconut source)
    """
    data RSSCloud = RSSCloud {
        rssCloudDomain :: Maybe Text,
        rssCloudPort :: Maybe Text,  -- (not an Integer)
        rssCloudPath :: Maybe Text,
        rssCloudRegisterProcedure :: Maybe Text,
        rssCloudProtocol :: Maybe Text,
        rssCloudAttrs :: [Attr]
    }
    """  #221 (line in Coconut source)


    __slots__ = ()  #204 (line in Coconut source)
    _coconut_is_data = True  #204 (line in Coconut source)
    __match_args__ = ('rssCloudDomain', 'rssCloudPort', 'rssCloudPath', 'rssCloudRegisterProcedure', 'rssCloudProtocol', 'rssCloudAttrs')  #204 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #204 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #204 (line in Coconut source)
    def __eq__(self, other):  #204 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #204 (line in Coconut source)
    def __hash__(self):  #204 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        rssCloudDomain: Maybe[str]  #204 (line in Coconut source)
        rssCloudPort: Maybe[str]  #204 (line in Coconut source)
        rssCloudPath: Maybe[str]  #204 (line in Coconut source)
        rssCloudRegisterProcedure: Maybe[str]  #204 (line in Coconut source)
        rssCloudProtocol: Maybe[str]  #204 (line in Coconut source)
        rssCloudAttrs: _coconut.typing.Sequence[Attr]  #204 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #204 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #204 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #204 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #204 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #204 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rssCloudDomain, rssCloudPort, rssCloudPath, rssCloudRegisterProcedure, rssCloudProtocol, rssCloudAttrs,) = _coconut.data_field_getters(6)  #204 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #204 (line in Coconut source)
    def __new__(cls,  #204 (line in Coconut source)
        rssCloudDomain: Maybe[str]=nothing,  #205 (line in Coconut source)
        rssCloudPort: Maybe[str]=nothing,  #206 (line in Coconut source)
        rssCloudPath: Maybe[str]=nothing,  #207 (line in Coconut source)
        rssCloudRegisterProcedure: Maybe[str]=nothing,  #208 (line in Coconut source)
        rssCloudProtocol: Maybe[str]=nothing,  #209 (line in Coconut source)
        rssCloudAttrs: _coconut.typing.Sequence[Attr]=()):  #210 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rssCloudDomain, rssCloudPort, rssCloudPath, rssCloudRegisterProcedure, rssCloudProtocol, rssCloudAttrs))  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5]}  #204 (line in Coconut source)
        _field_defaults = {"rssCloudDomain": __new__.__defaults__[0], "rssCloudPort": __new__.__defaults__[1], "rssCloudPath": __new__.__defaults__[2], "rssCloudRegisterProcedure": __new__.__defaults__[3], "rssCloudProtocol": __new__.__defaults__[4], "rssCloudAttrs": __new__.__defaults__[5]}  #204 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rssCloudDomain', 'rssCloudPort', 'rssCloudPath', 'rssCloudRegisterProcedure', 'rssCloudProtocol', 'rssCloudAttrs'))  #204 (line in Coconut source)

class RSSTextInput(_coconut.NamedTuple("RSSTextInput", [("rssTextInputTitle", 'str'), ("rssTextInputDesc", 'str'), ("rssTextInputName", 'str'), ("rssTextInputLink", 'str'), ("rssTextInputAttrs", '_coconut.typing.Sequence[Attr]'), ("rssTextInputOther", '_coconut.typing.Sequence[Element]')])):  #224 (line in Coconut source)
    """
    data RSSTextInput = RSSTextInput {
        rssTextInputTitle :: Text,
        rssTextInputDesc :: Text,
        rssTextInputName :: Text,
        rssTextInputLink :: URLString,
        rssTextInputAttrs :: [Attr],
        rssTextInputOther :: [Element]
    }
    """  #241 (line in Coconut source)


    __slots__ = ()  #224 (line in Coconut source)
    _coconut_is_data = True  #224 (line in Coconut source)
    __match_args__ = ('rssTextInputTitle', 'rssTextInputDesc', 'rssTextInputName', 'rssTextInputLink', 'rssTextInputAttrs', 'rssTextInputOther')  #224 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #224 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #224 (line in Coconut source)
    def __eq__(self, other):  #224 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #224 (line in Coconut source)
    def __hash__(self):  #224 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        rssTextInputTitle: str  #224 (line in Coconut source)
        rssTextInputDesc: str  #224 (line in Coconut source)
        rssTextInputName: str  #224 (line in Coconut source)
        rssTextInputLink: str  #224 (line in Coconut source)
        rssTextInputAttrs: _coconut.typing.Sequence[Attr]  #224 (line in Coconut source)
        rssTextInputOther: _coconut.typing.Sequence[Element]  #224 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #224 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #224 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #224 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #224 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #224 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (rssTextInputTitle, rssTextInputDesc, rssTextInputName, rssTextInputLink, rssTextInputAttrs, rssTextInputOther,) = _coconut.data_field_getters(6)  #224 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #224 (line in Coconut source)
    def __new__(cls,  #224 (line in Coconut source)
        rssTextInputTitle: str,  #225 (line in Coconut source)
        rssTextInputDesc: str,  #226 (line in Coconut source)
        rssTextInputName: str,  #227 (line in Coconut source)
        rssTextInputLink: str,  #228 (line in Coconut source)
        rssTextInputAttrs: _coconut.typing.Sequence[Attr]=(),  #229 (line in Coconut source)
        rssTextInputOther: _coconut.typing.Sequence[Element]=()):  #230 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (rssTextInputTitle, rssTextInputDesc, rssTextInputName, rssTextInputLink, rssTextInputAttrs, rssTextInputOther))  #224 (line in Coconut source)
    if not TYPE_CHECKING:  #224 (line in Coconut source)
        _coconut_data_defaults = {4: __new__.__defaults__[0], 5: __new__.__defaults__[1]}  #224 (line in Coconut source)
        _field_defaults = {"rssTextInputAttrs": __new__.__defaults__[0], "rssTextInputOther": __new__.__defaults__[1]}  #224 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('rssTextInputTitle', 'rssTextInputDesc', 'rssTextInputName', 'rssTextInputLink', 'rssTextInputAttrs', 'rssTextInputOther'))  #224 (line in Coconut source)

def nullRSS(title: str, link: str) -> RSS:  #244 (line in Coconut source)
    """
    nullRSS :: Text -> URLString -> RSS
    """  #247 (line in Coconut source)
    return RSS("2.0", (), nullChannel(title, link))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullRSS)  #244 (line in Coconut source)


def nullChannel(title: str, link: str) -> RSSChannel:  #251 (line in Coconut source)
    """
    nullChannel :: Text -> URLString -> RSSChannel
    -- whose description is its title
    """  #255 (line in Coconut source)
    return RSSChannel(title, link, title)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullChannel)  #251 (line in Coconut source)


def nullItem(title: str) -> RSSItem:  #259 (line in Coconut source)
    """
    nullItem :: Text -> RSSItem
    """  #262 (line in Coconut source)
    return RSSItem(Just(title))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullItem)  #259 (line in Coconut source)


def nullSource(url: str, title: str) -> RSSSource:  #266 (line in Coconut source)
    """
    nullSource :: URLString -> Text -> RSSSource
    """  #269 (line in Coconut source)
    return RSSSource(url, (), title)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullSource)  #266 (line in Coconut source)


def nullEnclosure(url: str, length: Maybe[int], media_type: str) -> RSSEnclosure:  #273 (line in Coconut source)
    """
    nullEnclosure :: URLString -> Maybe Integer -> Text -> RSSEnclosure
    """  #276 (line in Coconut source)
    return RSSEnclosure(url, length, media_type)  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullEnclosure)  #273 (line in Coconut source)


def newCategory(value: str) -> RSSCategory:  #280 (line in Coconut source)
    """
    newCategory :: Text -> RSSCategory
    """  #283 (line in Coconut source)
    return RSSCategory(rssCategoryValue=value)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCategory)  #280 (line in Coconut source)


def nullGuid(value: str) -> RSSGuid:  #287 (line in Coconut source)
    """
    nullGuid :: Text -> RSSGuid
    """  #290 (line in Coconut source)
    return RSSGuid(rssGuidValue=value)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullGuid)  #287 (line in Coconut source)


def nullPermaGuid(url: str) -> RSSGuid:  #294 (line in Coconut source)
    """
    nullPermaGuid :: Text -> RSSGuid
    -- whose value is the item's permanent URL
    """  #298 (line in Coconut source)
    return RSSGuid(Just(True), (), url)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullPermaGuid)  #294 (line in Coconut source)


def nullImage(url: str, title: str, link: str) -> RSSImage:  #302 (line in Coconut source)
    """
    nullImage :: URLString -> Text -> URLString -> RSSImage
    """  #305 (line in Coconut source)
    return RSSImage(url, title, link)  #306 (line in Coconut source)


#: nullCloud :: RSSCloud
if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullImage)  #302 (line in Coconut source)


nullCloud: RSSCloud = RSSCloud()  #310 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #310 (line in Coconut source)


def nullTextInput(title: str, name: str, link: str) -> RSSTextInput:  #313 (line in Coconut source)
    """
    nullTextInput :: Text -> Text -> URLString -> RSSTextInput
    """  #316 (line in Coconut source)
    return RSSTextInput(title, title, name, link)  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullTextInput)  #313 (line in Coconut source)


__all__ = [  #320 (line in Coconut source)
    "RSS",  #321 (line in Coconut source)
    "URLString",  #322 (line in Coconut source)
    "DateString",  #323 (line in Coconut source)
    "RSSChannel",  #324 (line in Coconut source)
    "RSSItem",  #325 (line in Coconut source)
    "RSSSource",  #326 (line in Coconut source)
    "RSSEnclosure",  #327 (line in Coconut source)
    "RSSCategory",  #328 (line in Coconut source)
    "RSSGuid",  #329 (line in Coconut source)
    "RSSImage",  #330 (line in Coconut source)
    "RSSCloud",  #331 (line in Coconut source)
    "RSSTextInput",  #332 (line in Coconut source)
    "nullRSS",  #333 (line in Coconut source)
    "nullChannel",  #334 (line in Coconut source)
    "nullItem",  #335 (line in Coconut source)
    "nullSource",  #336 (line in Coconut source)
    "nullEnclosure",  #337 (line in Coconut source)
    "newCategory",  #338 (line in Coconut source)
    "nullGuid",  #339 (line in Coconut source)
    "nullPermaGuid",  #340 (line in Coconut source)
    "nullImage",  #341 (line in Coconut source)
    "nullCloud",  #342 (line in Coconut source)
    "nullTextInput"]  #343 (line in Coconut source)
