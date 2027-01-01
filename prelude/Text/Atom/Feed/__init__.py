#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbd160271

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Text/Atom/Feed/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Atom.Feed (the feed package): what's in an Atom feed (RFC 4287).

    feed = nullFeed("https://example.com/", TextString("Notes"), "2026-01-31T12:00:00Z")._replace(
        feedAuthors=[nullPerson._replace(personName="Ada")],
        feedEntries=[nullEntry("https://example.com/1", TextString("One"), "2026-01-31T12:00:00Z")],
    )
    textFeed(feed)  # Just('<?xml version="1.0" encoding="UTF-8"?><feed xmlns="http://www.w3.org/2005/Atom">...')

textFeed is in Text.Atom.Feed.Export, and elementFeed, which reads one, in .Import; for
any kind of feed, see Text.Feed. Every field that isn't required has a default, so
Entry(..., entrySummary=Just(TextString("..."))) works as well as nullEntry does.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



import prelude.Text.Atom.Feed.Link  # NOQA (it has a type's name, so it has to be first)  #15 (line in Coconut source)
from prelude.base.feeds import Attr  #16 (line in Coconut source)
from prelude.base.show import show  #17 (line in Coconut source)
from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
import prelude.Data.XML.Types as _XML  #19 (line in Coconut source)

#: type URI = Text
if TYPE_CHECKING:  #22 (line in Coconut source)
    URI = _coconut.TypeAliasType("URI", 'str')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    URI = _coconut_type_alias('URI', 'str', _coconut.globals())  #22 (line in Coconut source)

#: type NCName = Text
if TYPE_CHECKING:  #24 (line in Coconut source)
    NCName = _coconut.TypeAliasType("NCName", 'str')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    NCName = _coconut_type_alias('NCName', 'str', _coconut.globals())  #24 (line in Coconut source)

#: type Date = Text
#: -- as RFC 3339 has it, such as "2026-01-31T12:00:00Z"
if TYPE_CHECKING:  #27 (line in Coconut source)
    Date = _coconut.TypeAliasType("Date", 'str')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    Date = _coconut_type_alias('Date', 'str', _coconut.globals())  #27 (line in Coconut source)

#: type MediaType = Text
if TYPE_CHECKING:  #29 (line in Coconut source)
    MediaType = _coconut.TypeAliasType("MediaType", 'str')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    MediaType = _coconut_type_alias('MediaType', 'str', _coconut.globals())  #29 (line in Coconut source)



class _coconut_union_TextContent(_coconut.union_base):  #32 (line in Coconut source)
    """
    data TextContent = TextString Text | HTMLString Text | XHTMLString Element
    """  #35 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TextString], _coconut.typing.Type[HTMLString], _coconut.typing.Type[XHTMLString]], ...]]'  #32 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TextContent]]'  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        _coconut_union_variants = ('TextString', 'HTMLString', 'XHTMLString')  #32 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TextContent = _coconut.class_named(_coconut_py_str('TextContent'))(_coconut_union_TextContent)  #32 (line in Coconut source)
class TextString(_coconut_union_TextContent, _coconut.NamedTuple("TextString", [("text", 'str')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('text',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        text: str  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #36 (line in Coconut source)
class HTMLString(_coconut_union_TextContent, _coconut.NamedTuple("HTMLString", [("html", 'str')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('html',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        html: str  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (html,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('html',))  #37 (line in Coconut source)
class XHTMLString(_coconut_union_TextContent, _coconut.NamedTuple("XHTMLString", [("element", '_XML.Element')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('element',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        element: _XML.Element  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (element,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('element',))  #38 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    TextContent: _coconut.typing.TypeAlias = TextString | HTMLString | XHTMLString  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union_TextContent.__union_variants__ = (TextString, HTMLString, XHTMLString)  #32 (line in Coconut source)
    _coconut_union_TextContent.__union__ = _coconut_union_TextContent  #32 (line in Coconut source)
    TextContent = _coconut_union_TextContent  #32 (line in Coconut source)

class _coconut_union_EntryContent(_coconut.union_base):  #41 (line in Coconut source)
    """
    data EntryContent = TextContent Text | HTMLContent Text | XHTMLContent Element | MixedContent (Maybe Text) [Node] | ExternalContent (Maybe MediaType) URI
    -- Haskell's TextContent is PlainContent here, since a type has that name
    """  #45 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    if TYPE_CHECKING:  #41 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[PlainContent], _coconut.typing.Type[HTMLContent], _coconut.typing.Type[XHTMLContent], _coconut.typing.Type[MixedContent], _coconut.typing.Type[ExternalContent]], ...]]'  #41 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EntryContent]]'  #41 (line in Coconut source)
    else:  #41 (line in Coconut source)
        _coconut_union_variants = ('PlainContent', 'HTMLContent', 'XHTMLContent', 'MixedContent', 'ExternalContent')  #41 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_EntryContent = _coconut.class_named(_coconut_py_str('EntryContent'))(_coconut_union_EntryContent)  #41 (line in Coconut source)
class PlainContent(_coconut_union_EntryContent, _coconut.NamedTuple("PlainContent", [("text", 'str')]), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('text',)  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        text: str  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #46 (line in Coconut source)
class HTMLContent(_coconut_union_EntryContent, _coconut.NamedTuple("HTMLContent", [("html", 'str')]), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('html',)  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        html: str  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (html,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('html',))  #47 (line in Coconut source)
class XHTMLContent(_coconut_union_EntryContent, _coconut.NamedTuple("XHTMLContent", [("element", '_XML.Element')]), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('element',)  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        element: _XML.Element  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (element,) = _coconut.data_field_getters(1)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('element',))  #48 (line in Coconut source)
class MixedContent(_coconut_union_EntryContent, _coconut.NamedTuple("MixedContent", [("mediaType", 'Maybe[str]'), ("nodes", '_coconut.typing.Sequence[_XML.Node]')]), _coconut.union_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('mediaType', 'nodes')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        mediaType: Maybe[str]  #49 (line in Coconut source)
        nodes: _coconut.typing.Sequence[_XML.Node]  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mediaType, nodes,) = _coconut.data_field_getters(2)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mediaType', 'nodes'))  #49 (line in Coconut source)
class ExternalContent(_coconut_union_EntryContent, _coconut.NamedTuple("ExternalContent", [("mediaType", 'Maybe[str]'), ("uri", 'str')]), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('mediaType', 'uri')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        mediaType: Maybe[str]  #50 (line in Coconut source)
        uri: str  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mediaType, uri,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mediaType', 'uri'))  #50 (line in Coconut source)


if TYPE_CHECKING:  #41 (line in Coconut source)
    EntryContent: _coconut.typing.TypeAlias = PlainContent | HTMLContent | XHTMLContent | MixedContent | ExternalContent  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _coconut_union_EntryContent.__union_variants__ = (PlainContent, HTMLContent, XHTMLContent, MixedContent, ExternalContent)  #41 (line in Coconut source)
    _coconut_union_EntryContent.__union__ = _coconut_union_EntryContent  #41 (line in Coconut source)
    EntryContent = _coconut_union_EntryContent  #41 (line in Coconut source)

class Category(_coconut.NamedTuple("Category", [("catTerm", 'str'), ("catScheme", 'Maybe[str]'), ("catLabel", 'Maybe[str]'), ("catOther", '_coconut.typing.Sequence[_XML.Element]')])):  #53 (line in Coconut source)
    """
    data Category = Category {
        catTerm :: Text,
        catScheme :: Maybe URI,  -- identifies the categorization scheme
        catLabel :: Maybe Text,  -- for people to read
        catOther :: [Element]
    }
    """  #66 (line in Coconut source)


    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('catTerm', 'catScheme', 'catLabel', 'catOther')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        catTerm: str  #53 (line in Coconut source)
        catScheme: Maybe[str]  #53 (line in Coconut source)
        catLabel: Maybe[str]  #53 (line in Coconut source)
        catOther: _coconut.typing.Sequence[_XML.Element]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (catTerm, catScheme, catLabel, catOther,) = _coconut.data_field_getters(4)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    def __new__(cls,  #53 (line in Coconut source)
        catTerm: str,  #54 (line in Coconut source)
        catScheme: Maybe[str]=nothing,  #55 (line in Coconut source)
        catLabel: Maybe[str]=nothing,  #56 (line in Coconut source)
        catOther: _coconut.typing.Sequence[_XML.Element]=()):  #57 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (catTerm, catScheme, catLabel, catOther))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #53 (line in Coconut source)
        _field_defaults = {"catScheme": __new__.__defaults__[0], "catLabel": __new__.__defaults__[1], "catOther": __new__.__defaults__[2]}  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('catTerm', 'catScheme', 'catLabel', 'catOther'))  #53 (line in Coconut source)

class Generator(_coconut.NamedTuple("Generator", [("genURI", 'Maybe[str]'), ("genVersion", 'Maybe[str]'), ("genText", 'str')])):  #69 (line in Coconut source)
    """
    data Generator = Generator {genURI :: Maybe URI, genVersion :: Maybe Text, genText :: Text}
    """  #76 (line in Coconut source)


    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('genURI', 'genVersion', 'genText')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        genURI: Maybe[str]  #69 (line in Coconut source)
        genVersion: Maybe[str]  #69 (line in Coconut source)
        genText: str  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (genURI, genVersion, genText,) = _coconut.data_field_getters(3)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    def __new__(cls,  #69 (line in Coconut source)
        genURI: Maybe[str]=nothing,  #70 (line in Coconut source)
        genVersion: Maybe[str]=nothing,  #71 (line in Coconut source)
        genText: str=""):  #72 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (genURI, genVersion, genText))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #69 (line in Coconut source)
        _field_defaults = {"genURI": __new__.__defaults__[0], "genVersion": __new__.__defaults__[1], "genText": __new__.__defaults__[2]}  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('genURI', 'genVersion', 'genText'))  #69 (line in Coconut source)

class Link(_coconut.NamedTuple("Link", [("linkHref", 'str'), ("linkRel", 'Maybe[Either[str, str]]'), ("linkType", 'Maybe[str]'), ("linkHrefLang", 'Maybe[str]'), ("linkTitle", 'Maybe[str]'), ("linkLength", 'Maybe[str]'), ("linkAttrs", '_coconut.typing.Sequence[Attr]'), ("linkOther", '_coconut.typing.Sequence[_XML.Element]')])):  #79 (line in Coconut source)
    """
    data Link = Link {
        linkHref :: URI,
        linkRel :: Maybe (Either NCName URI),
        linkType :: Maybe MediaType,
        linkHrefLang :: Maybe Text,
        linkTitle :: Maybe Text,
        linkLength :: Maybe Text,
        linkAttrs :: [Attr],
        linkOther :: [Element]
    }
    """  #100 (line in Coconut source)


    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('linkHref', 'linkRel', 'linkType', 'linkHrefLang', 'linkTitle', 'linkLength', 'linkAttrs', 'linkOther')  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        linkHref: str  #79 (line in Coconut source)
        linkRel: Maybe[Either[str, str]]  #79 (line in Coconut source)
        linkType: Maybe[str]  #79 (line in Coconut source)
        linkHrefLang: Maybe[str]  #79 (line in Coconut source)
        linkTitle: Maybe[str]  #79 (line in Coconut source)
        linkLength: Maybe[str]  #79 (line in Coconut source)
        linkAttrs: _coconut.typing.Sequence[Attr]  #79 (line in Coconut source)
        linkOther: _coconut.typing.Sequence[_XML.Element]  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (linkHref, linkRel, linkType, linkHrefLang, linkTitle, linkLength, linkAttrs, linkOther,) = _coconut.data_field_getters(8)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    def __new__(cls,  #79 (line in Coconut source)
        linkHref: str,  #80 (line in Coconut source)
        linkRel: Maybe[Either[str, str]]=nothing,  #81 (line in Coconut source)
        linkType: Maybe[str]=nothing,  #82 (line in Coconut source)
        linkHrefLang: Maybe[str]=nothing,  #83 (line in Coconut source)
        linkTitle: Maybe[str]=nothing,  #84 (line in Coconut source)
        linkLength: Maybe[str]=nothing,  #85 (line in Coconut source)
        linkAttrs: _coconut.typing.Sequence[Attr]=(),  #86 (line in Coconut source)
        linkOther: _coconut.typing.Sequence[_XML.Element]=()):  #87 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (linkHref, linkRel, linkType, linkHrefLang, linkTitle, linkLength, linkAttrs, linkOther))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4], 6: __new__.__defaults__[5], 7: __new__.__defaults__[6]}  #79 (line in Coconut source)
        _field_defaults = {"linkRel": __new__.__defaults__[0], "linkType": __new__.__defaults__[1], "linkHrefLang": __new__.__defaults__[2], "linkTitle": __new__.__defaults__[3], "linkLength": __new__.__defaults__[4], "linkAttrs": __new__.__defaults__[5], "linkOther": __new__.__defaults__[6]}  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('linkHref', 'linkRel', 'linkType', 'linkHrefLang', 'linkTitle', 'linkLength', 'linkAttrs', 'linkOther'))  #79 (line in Coconut source)

class Person(_coconut.NamedTuple("Person", [("personName", 'str'), ("personURI", 'Maybe[str]'), ("personEmail", 'Maybe[str]'), ("personOther", '_coconut.typing.Sequence[_XML.Element]')])):  #103 (line in Coconut source)
    """
    data Person = Person {personName :: Text, personURI :: Maybe URI, personEmail :: Maybe Text, personOther :: [Element]}
    """  #111 (line in Coconut source)


    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('personName', 'personURI', 'personEmail', 'personOther')  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        personName: str  #103 (line in Coconut source)
        personURI: Maybe[str]  #103 (line in Coconut source)
        personEmail: Maybe[str]  #103 (line in Coconut source)
        personOther: _coconut.typing.Sequence[_XML.Element]  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (personName, personURI, personEmail, personOther,) = _coconut.data_field_getters(4)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    def __new__(cls,  #103 (line in Coconut source)
        personName: str="",  #104 (line in Coconut source)
        personURI: Maybe[str]=nothing,  #105 (line in Coconut source)
        personEmail: Maybe[str]=nothing,  #106 (line in Coconut source)
        personOther: _coconut.typing.Sequence[_XML.Element]=()):  #107 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (personName, personURI, personEmail, personOther))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #103 (line in Coconut source)
        _field_defaults = {"personName": __new__.__defaults__[0], "personURI": __new__.__defaults__[1], "personEmail": __new__.__defaults__[2], "personOther": __new__.__defaults__[3]}  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('personName', 'personURI', 'personEmail', 'personOther'))  #103 (line in Coconut source)

class Source(_coconut.NamedTuple("Source", [("sourceAuthors", '_coconut.typing.Sequence[Person]'), ("sourceCategories", '_coconut.typing.Sequence[Category]'), ("sourceGenerator", 'Maybe[Generator]'), ("sourceIcon", 'Maybe[str]'), ("sourceId", 'Maybe[str]'), ("sourceLinks", '_coconut.typing.Sequence[Link]'), ("sourceLogo", 'Maybe[str]'), ("sourceRights", 'Maybe[TextContent]'), ("sourceSubtitle", 'Maybe[TextContent]'), ("sourceTitle", 'Maybe[TextContent]'), ("sourceUpdated", 'Maybe[str]'), ("sourceOther", '_coconut.typing.Sequence[_XML.Element]')])):  #114 (line in Coconut source)
    """
    data Source = Source {
        sourceAuthors :: [Person],
        sourceCategories :: [Category],
        sourceGenerator :: Maybe Generator,
        sourceIcon :: Maybe URI,
        sourceId :: Maybe URI,
        sourceLinks :: [Link],
        sourceLogo :: Maybe URI,
        sourceRights :: Maybe TextContent,
        sourceSubtitle :: Maybe TextContent,
        sourceTitle :: Maybe TextContent,
        sourceUpdated :: Maybe Date,
        sourceOther :: [Element]
    }
    -- the feed that an entry was copied from
    """  #144 (line in Coconut source)


    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('sourceAuthors', 'sourceCategories', 'sourceGenerator', 'sourceIcon', 'sourceId', 'sourceLinks', 'sourceLogo', 'sourceRights', 'sourceSubtitle', 'sourceTitle', 'sourceUpdated', 'sourceOther')  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        sourceAuthors: _coconut.typing.Sequence[Person]  #114 (line in Coconut source)
        sourceCategories: _coconut.typing.Sequence[Category]  #114 (line in Coconut source)
        sourceGenerator: Maybe[Generator]  #114 (line in Coconut source)
        sourceIcon: Maybe[str]  #114 (line in Coconut source)
        sourceId: Maybe[str]  #114 (line in Coconut source)
        sourceLinks: _coconut.typing.Sequence[Link]  #114 (line in Coconut source)
        sourceLogo: Maybe[str]  #114 (line in Coconut source)
        sourceRights: Maybe[TextContent]  #114 (line in Coconut source)
        sourceSubtitle: Maybe[TextContent]  #114 (line in Coconut source)
        sourceTitle: Maybe[TextContent]  #114 (line in Coconut source)
        sourceUpdated: Maybe[str]  #114 (line in Coconut source)
        sourceOther: _coconut.typing.Sequence[_XML.Element]  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sourceAuthors, sourceCategories, sourceGenerator, sourceIcon, sourceId, sourceLinks, sourceLogo, sourceRights, sourceSubtitle, sourceTitle, sourceUpdated, sourceOther,) = _coconut.data_field_getters(12)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    def __new__(cls,  #114 (line in Coconut source)
        sourceAuthors: _coconut.typing.Sequence[Person]=(),  #115 (line in Coconut source)
        sourceCategories: _coconut.typing.Sequence[Category]=(),  #116 (line in Coconut source)
        sourceGenerator: Maybe[Generator]=nothing,  #117 (line in Coconut source)
        sourceIcon: Maybe[str]=nothing,  #118 (line in Coconut source)
        sourceId: Maybe[str]=nothing,  #119 (line in Coconut source)
        sourceLinks: _coconut.typing.Sequence[Link]=(),  #120 (line in Coconut source)
        sourceLogo: Maybe[str]=nothing,  #121 (line in Coconut source)
        sourceRights: Maybe[TextContent]=nothing,  #122 (line in Coconut source)
        sourceSubtitle: Maybe[TextContent]=nothing,  #123 (line in Coconut source)
        sourceTitle: Maybe[TextContent]=nothing,  #124 (line in Coconut source)
        sourceUpdated: Maybe[str]=nothing,  #125 (line in Coconut source)
        sourceOther: _coconut.typing.Sequence[_XML.Element]=()):  #126 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (sourceAuthors, sourceCategories, sourceGenerator, sourceIcon, sourceId, sourceLinks, sourceLogo, sourceRights, sourceSubtitle, sourceTitle, sourceUpdated, sourceOther))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11]}  #114 (line in Coconut source)
        _field_defaults = {"sourceAuthors": __new__.__defaults__[0], "sourceCategories": __new__.__defaults__[1], "sourceGenerator": __new__.__defaults__[2], "sourceIcon": __new__.__defaults__[3], "sourceId": __new__.__defaults__[4], "sourceLinks": __new__.__defaults__[5], "sourceLogo": __new__.__defaults__[6], "sourceRights": __new__.__defaults__[7], "sourceSubtitle": __new__.__defaults__[8], "sourceTitle": __new__.__defaults__[9], "sourceUpdated": __new__.__defaults__[10], "sourceOther": __new__.__defaults__[11]}  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sourceAuthors', 'sourceCategories', 'sourceGenerator', 'sourceIcon', 'sourceId', 'sourceLinks', 'sourceLogo', 'sourceRights', 'sourceSubtitle', 'sourceTitle', 'sourceUpdated', 'sourceOther'))  #114 (line in Coconut source)

class InReplyTo(_coconut.NamedTuple("InReplyTo", [("replyToRef", 'str'), ("replyToHRef", 'Maybe[str]'), ("replyToType", 'Maybe[str]'), ("replyToSource", 'Maybe[str]'), ("replyToOther", '_coconut.typing.Sequence[Attr]'), ("replyToContent", '_coconut.typing.Sequence[_XML.Node]')])):  #147 (line in Coconut source)
    """
    data InReplyTo = InReplyTo {
        replyToRef :: URI,
        replyToHRef :: Maybe URI,
        replyToType :: Maybe MediaType,
        replyToSource :: Maybe URI,
        replyToOther :: [Attr],
        replyToContent :: [Node]
    }
    -- what an entry is a reply to (RFC 4685)
    """  #165 (line in Coconut source)


    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('replyToRef', 'replyToHRef', 'replyToType', 'replyToSource', 'replyToOther', 'replyToContent')  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        replyToRef: str  #147 (line in Coconut source)
        replyToHRef: Maybe[str]  #147 (line in Coconut source)
        replyToType: Maybe[str]  #147 (line in Coconut source)
        replyToSource: Maybe[str]  #147 (line in Coconut source)
        replyToOther: _coconut.typing.Sequence[Attr]  #147 (line in Coconut source)
        replyToContent: _coconut.typing.Sequence[_XML.Node]  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (replyToRef, replyToHRef, replyToType, replyToSource, replyToOther, replyToContent,) = _coconut.data_field_getters(6)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    def __new__(cls,  #147 (line in Coconut source)
        replyToRef: str,  #148 (line in Coconut source)
        replyToHRef: Maybe[str]=nothing,  #149 (line in Coconut source)
        replyToType: Maybe[str]=nothing,  #150 (line in Coconut source)
        replyToSource: Maybe[str]=nothing,  #151 (line in Coconut source)
        replyToOther: _coconut.typing.Sequence[Attr]=(),  #152 (line in Coconut source)
        replyToContent: _coconut.typing.Sequence[_XML.Node]=()):  #153 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (replyToRef, replyToHRef, replyToType, replyToSource, replyToOther, replyToContent))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3], 5: __new__.__defaults__[4]}  #147 (line in Coconut source)
        _field_defaults = {"replyToHRef": __new__.__defaults__[0], "replyToType": __new__.__defaults__[1], "replyToSource": __new__.__defaults__[2], "replyToOther": __new__.__defaults__[3], "replyToContent": __new__.__defaults__[4]}  #147 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('replyToRef', 'replyToHRef', 'replyToType', 'replyToSource', 'replyToOther', 'replyToContent'))  #147 (line in Coconut source)

class InReplyTotal(_coconut.NamedTuple("InReplyTotal", [("replyToTotal", 'int'), ("replyToTotalOther", '_coconut.typing.Sequence[Attr]')])):  #168 (line in Coconut source)
    """
    data InReplyTotal = InReplyTotal {replyToTotal :: Integer, replyToTotalOther :: [Attr]}
    """  #171 (line in Coconut source)


    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('replyToTotal', 'replyToTotalOther')  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        replyToTotal: int  #168 (line in Coconut source)
        replyToTotalOther: _coconut.typing.Sequence[Attr]  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (replyToTotal, replyToTotalOther,) = _coconut.data_field_getters(2)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)
    def __new__(cls, replyToTotal: int, replyToTotalOther: _coconut.typing.Sequence[Attr]=()):  #168 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (replyToTotal, replyToTotalOther))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #168 (line in Coconut source)
        _field_defaults = {"replyToTotalOther": __new__.__defaults__[0]}  #168 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('replyToTotal', 'replyToTotalOther'))  #168 (line in Coconut source)

class Entry(_coconut.NamedTuple("Entry", [("entryId", 'str'), ("entryTitle", 'TextContent'), ("entryUpdated", 'str'), ("entryAuthors", '_coconut.typing.Sequence[Person]'), ("entryCategories", '_coconut.typing.Sequence[Category]'), ("entryContent", 'Maybe[EntryContent]'), ("entryContributor", '_coconut.typing.Sequence[Person]'), ("entryLinks", '_coconut.typing.Sequence[Link]'), ("entryPublished", 'Maybe[str]'), ("entryRights", 'Maybe[TextContent]'), ("entrySource", 'Maybe[Source]'), ("entrySummary", 'Maybe[TextContent]'), ("entryInReplyTo", 'Maybe[InReplyTo]'), ("entryInReplyTotal", 'Maybe[InReplyTotal]'), ("entryAttrs", '_coconut.typing.Sequence[Attr]'), ("entryOther", '_coconut.typing.Sequence[_XML.Element]')])):  #174 (line in Coconut source)
    """
    data Entry = Entry {
        entryId :: URI,
        entryTitle :: TextContent,
        entryUpdated :: Date,
        entryAuthors :: [Person],
        entryCategories :: [Category],
        entryContent :: Maybe EntryContent,
        entryContributor :: [Person],
        entryLinks :: [Link],
        entryPublished :: Maybe Date,
        entryRights :: Maybe TextContent,
        entrySource :: Maybe Source,
        entrySummary :: Maybe TextContent,
        entryInReplyTo :: Maybe InReplyTo,
        entryInReplyTotal :: Maybe InReplyTotal,
        entryAttrs :: [Attr],
        entryOther :: [Element]
    }
    """  #211 (line in Coconut source)


    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ('entryId', 'entryTitle', 'entryUpdated', 'entryAuthors', 'entryCategories', 'entryContent', 'entryContributor', 'entryLinks', 'entryPublished', 'entryRights', 'entrySource', 'entrySummary', 'entryInReplyTo', 'entryInReplyTotal', 'entryAttrs', 'entryOther')  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        entryId: str  #174 (line in Coconut source)
        entryTitle: TextContent  #174 (line in Coconut source)
        entryUpdated: str  #174 (line in Coconut source)
        entryAuthors: _coconut.typing.Sequence[Person]  #174 (line in Coconut source)
        entryCategories: _coconut.typing.Sequence[Category]  #174 (line in Coconut source)
        entryContent: Maybe[EntryContent]  #174 (line in Coconut source)
        entryContributor: _coconut.typing.Sequence[Person]  #174 (line in Coconut source)
        entryLinks: _coconut.typing.Sequence[Link]  #174 (line in Coconut source)
        entryPublished: Maybe[str]  #174 (line in Coconut source)
        entryRights: Maybe[TextContent]  #174 (line in Coconut source)
        entrySource: Maybe[Source]  #174 (line in Coconut source)
        entrySummary: Maybe[TextContent]  #174 (line in Coconut source)
        entryInReplyTo: Maybe[InReplyTo]  #174 (line in Coconut source)
        entryInReplyTotal: Maybe[InReplyTotal]  #174 (line in Coconut source)
        entryAttrs: _coconut.typing.Sequence[Attr]  #174 (line in Coconut source)
        entryOther: _coconut.typing.Sequence[_XML.Element]  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entryId, entryTitle, entryUpdated, entryAuthors, entryCategories, entryContent, entryContributor, entryLinks, entryPublished, entryRights, entrySource, entrySummary, entryInReplyTo, entryInReplyTotal, entryAttrs, entryOther,) = _coconut.data_field_getters(16)  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)
    def __new__(cls,  #174 (line in Coconut source)
        entryId: str,  #175 (line in Coconut source)
        entryTitle: TextContent,  #176 (line in Coconut source)
        entryUpdated: str,  #177 (line in Coconut source)
        entryAuthors: _coconut.typing.Sequence[Person]=(),  #178 (line in Coconut source)
        entryCategories: _coconut.typing.Sequence[Category]=(),  #179 (line in Coconut source)
        entryContent: Maybe[EntryContent]=nothing,  #180 (line in Coconut source)
        entryContributor: _coconut.typing.Sequence[Person]=(),  #181 (line in Coconut source)
        entryLinks: _coconut.typing.Sequence[Link]=(),  #182 (line in Coconut source)
        entryPublished: Maybe[str]=nothing,  #183 (line in Coconut source)
        entryRights: Maybe[TextContent]=nothing,  #184 (line in Coconut source)
        entrySource: Maybe[Source]=nothing,  #185 (line in Coconut source)
        entrySummary: Maybe[TextContent]=nothing,  #186 (line in Coconut source)
        entryInReplyTo: Maybe[InReplyTo]=nothing,  #187 (line in Coconut source)
        entryInReplyTotal: Maybe[InReplyTotal]=nothing,  #188 (line in Coconut source)
        entryAttrs: _coconut.typing.Sequence[Attr]=(),  #189 (line in Coconut source)
        entryOther: _coconut.typing.Sequence[_XML.Element]=()):  #190 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (entryId, entryTitle, entryUpdated, entryAuthors, entryCategories, entryContent, entryContributor, entryLinks, entryPublished, entryRights, entrySource, entrySummary, entryInReplyTo, entryInReplyTotal, entryAttrs, entryOther))  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1], 5: __new__.__defaults__[2], 6: __new__.__defaults__[3], 7: __new__.__defaults__[4], 8: __new__.__defaults__[5], 9: __new__.__defaults__[6], 10: __new__.__defaults__[7], 11: __new__.__defaults__[8], 12: __new__.__defaults__[9], 13: __new__.__defaults__[10], 14: __new__.__defaults__[11], 15: __new__.__defaults__[12]}  #174 (line in Coconut source)
        _field_defaults = {"entryAuthors": __new__.__defaults__[0], "entryCategories": __new__.__defaults__[1], "entryContent": __new__.__defaults__[2], "entryContributor": __new__.__defaults__[3], "entryLinks": __new__.__defaults__[4], "entryPublished": __new__.__defaults__[5], "entryRights": __new__.__defaults__[6], "entrySource": __new__.__defaults__[7], "entrySummary": __new__.__defaults__[8], "entryInReplyTo": __new__.__defaults__[9], "entryInReplyTotal": __new__.__defaults__[10], "entryAttrs": __new__.__defaults__[11], "entryOther": __new__.__defaults__[12]}  #174 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entryId', 'entryTitle', 'entryUpdated', 'entryAuthors', 'entryCategories', 'entryContent', 'entryContributor', 'entryLinks', 'entryPublished', 'entryRights', 'entrySource', 'entrySummary', 'entryInReplyTo', 'entryInReplyTotal', 'entryAttrs', 'entryOther'))  #174 (line in Coconut source)

class Feed(_coconut.NamedTuple("Feed", [("feedId", 'str'), ("feedTitle", 'TextContent'), ("feedUpdated", 'str'), ("feedAuthors", '_coconut.typing.Sequence[Person]'), ("feedCategories", '_coconut.typing.Sequence[Category]'), ("feedContributors", '_coconut.typing.Sequence[Person]'), ("feedGenerator", 'Maybe[Generator]'), ("feedIcon", 'Maybe[str]'), ("feedLinks", '_coconut.typing.Sequence[Link]'), ("feedLogo", 'Maybe[str]'), ("feedRights", 'Maybe[TextContent]'), ("feedSubtitle", 'Maybe[TextContent]'), ("feedEntries", '_coconut.typing.Sequence[Entry]'), ("feedAttrs", '_coconut.typing.Sequence[Attr]'), ("feedOther", '_coconut.typing.Sequence[_XML.Element]')])):  #214 (line in Coconut source)
    """
    data Feed = Feed {
        feedId :: URI,
        feedTitle :: TextContent,
        feedUpdated :: Date,
        feedAuthors :: [Person],
        feedCategories :: [Category],
        feedContributors :: [Person],
        feedGenerator :: Maybe Generator,
        feedIcon :: Maybe URI,
        feedLinks :: [Link],
        feedLogo :: Maybe URI,
        feedRights :: Maybe TextContent,
        feedSubtitle :: Maybe TextContent,
        feedEntries :: [Entry],
        feedAttrs :: [Attr],
        feedOther :: [Element]
    }
    """  #249 (line in Coconut source)


    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ('feedId', 'feedTitle', 'feedUpdated', 'feedAuthors', 'feedCategories', 'feedContributors', 'feedGenerator', 'feedIcon', 'feedLinks', 'feedLogo', 'feedRights', 'feedSubtitle', 'feedEntries', 'feedAttrs', 'feedOther')  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        feedId: str  #214 (line in Coconut source)
        feedTitle: TextContent  #214 (line in Coconut source)
        feedUpdated: str  #214 (line in Coconut source)
        feedAuthors: _coconut.typing.Sequence[Person]  #214 (line in Coconut source)
        feedCategories: _coconut.typing.Sequence[Category]  #214 (line in Coconut source)
        feedContributors: _coconut.typing.Sequence[Person]  #214 (line in Coconut source)
        feedGenerator: Maybe[Generator]  #214 (line in Coconut source)
        feedIcon: Maybe[str]  #214 (line in Coconut source)
        feedLinks: _coconut.typing.Sequence[Link]  #214 (line in Coconut source)
        feedLogo: Maybe[str]  #214 (line in Coconut source)
        feedRights: Maybe[TextContent]  #214 (line in Coconut source)
        feedSubtitle: Maybe[TextContent]  #214 (line in Coconut source)
        feedEntries: _coconut.typing.Sequence[Entry]  #214 (line in Coconut source)
        feedAttrs: _coconut.typing.Sequence[Attr]  #214 (line in Coconut source)
        feedOther: _coconut.typing.Sequence[_XML.Element]  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (feedId, feedTitle, feedUpdated, feedAuthors, feedCategories, feedContributors, feedGenerator, feedIcon, feedLinks, feedLogo, feedRights, feedSubtitle, feedEntries, feedAttrs, feedOther,) = _coconut.data_field_getters(15)  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)
    def __new__(cls,  #214 (line in Coconut source)
        feedId: str,  #215 (line in Coconut source)
        feedTitle: TextContent,  #216 (line in Coconut source)
        feedUpdated: str,  #217 (line in Coconut source)
        feedAuthors: _coconut.typing.Sequence[Person]=(),  #218 (line in Coconut source)
        feedCategories: _coconut.typing.Sequence[Category]=(),  #219 (line in Coconut source)
        feedContributors: _coconut.typing.Sequence[Person]=(),  #220 (line in Coconut source)
        feedGenerator: Maybe[Generator]=nothing,  #221 (line in Coconut source)
        feedIcon: Maybe[str]=nothing,  #222 (line in Coconut source)
        feedLinks: _coconut.typing.Sequence[Link]=(),  #223 (line in Coconut source)
        feedLogo: Maybe[str]=nothing,  #224 (line in Coconut source)
        feedRights: Maybe[TextContent]=nothing,  #225 (line in Coconut source)
        feedSubtitle: Maybe[TextContent]=nothing,  #226 (line in Coconut source)
        feedEntries: _coconut.typing.Sequence[Entry]=(),  #227 (line in Coconut source)
        feedAttrs: _coconut.typing.Sequence[Attr]=(),  #228 (line in Coconut source)
        feedOther: _coconut.typing.Sequence[_XML.Element]=()):  #229 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (feedId, feedTitle, feedUpdated, feedAuthors, feedCategories, feedContributors, feedGenerator, feedIcon, feedLinks, feedLogo, feedRights, feedSubtitle, feedEntries, feedAttrs, feedOther))  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0], 4: __new__.__defaults__[1], 5: __new__.__defaults__[2], 6: __new__.__defaults__[3], 7: __new__.__defaults__[4], 8: __new__.__defaults__[5], 9: __new__.__defaults__[6], 10: __new__.__defaults__[7], 11: __new__.__defaults__[8], 12: __new__.__defaults__[9], 13: __new__.__defaults__[10], 14: __new__.__defaults__[11]}  #214 (line in Coconut source)
        _field_defaults = {"feedAuthors": __new__.__defaults__[0], "feedCategories": __new__.__defaults__[1], "feedContributors": __new__.__defaults__[2], "feedGenerator": __new__.__defaults__[3], "feedIcon": __new__.__defaults__[4], "feedLinks": __new__.__defaults__[5], "feedLogo": __new__.__defaults__[6], "feedRights": __new__.__defaults__[7], "feedSubtitle": __new__.__defaults__[8], "feedEntries": __new__.__defaults__[9], "feedAttrs": __new__.__defaults__[10], "feedOther": __new__.__defaults__[11]}  #214 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('feedId', 'feedTitle', 'feedUpdated', 'feedAuthors', 'feedCategories', 'feedContributors', 'feedGenerator', 'feedIcon', 'feedLinks', 'feedLogo', 'feedRights', 'feedSubtitle', 'feedEntries', 'feedAttrs', 'feedOther'))  #214 (line in Coconut source)

if TYPE_CHECKING:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    def txtToString(content: TextContent) -> str:  #252 (line in Coconut source)
        """
    txtToString :: TextContent -> String
    -- XHTML is shown as the Element that it is; Text.Feed.Query's contentToStr
    --  gives its text
    """  #252 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #252 (line in Coconut source)
            if _coconut.isinstance(content, TextString) or _coconut.isinstance(content, HTMLString) or _coconut.isinstance(content, XHTMLString):  #252 (line in Coconut source)
                pass  #252 (line in Coconut source)
            else:  #252 (line in Coconut source)
                _coconut.match_must_be_total(content)  #252 (line in Coconut source)
        if _coconut.isinstance(content, TextString):  #259 (line in Coconut source)
            text = content.text  #259 (line in Coconut source)
            return text  #259 (line in Coconut source)
        if _coconut.isinstance(content, HTMLString):  #260 (line in Coconut source)
            html = content.html  #260 (line in Coconut source)
            return html  #260 (line in Coconut source)
        if _coconut.isinstance(content, XHTMLString):  #261 (line in Coconut source)
            element = content.element  #261 (line in Coconut source)
            return show(element)  #261 (line in Coconut source)


        raise _coconut.NotImplementedError  #252 (line in Coconut source)
else:  #252 (line in Coconut source)
    @_coconut_tco  #252 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'TextContent', "return": 'str'})  #252 (line in Coconut source)
    def txtToString(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #252 (line in Coconut source)
        """
    txtToString :: TextContent -> String
    -- XHTML is shown as the Element that it is; Text.Feed.Query's contentToStr
    --  gives its text
    """  #252 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #252 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #252 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #252 (line in Coconut source)
        if not _coconut_match_check_0:  #259 (line in Coconut source)
            if _coconut_match_args_len == 1:  #259 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #259 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TextString):  #259 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is TextString and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, TextString, 'TextString', 1)  #259 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #259 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_1[0]  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_0 = True  #259 (line in Coconut source)
            if _coconut_match_check_0:  #259 (line in Coconut source)
                text = _coconut_match_set_name_text  #259 (line in Coconut source)

                return text  #259 (line in Coconut source)

        if not _coconut_match_check_0:  #260 (line in Coconut source)
            if _coconut_match_args_len == 1:  #260 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #260 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, HTMLString):  #260 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is HTMLString and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, HTMLString, 'HTMLString', 1)  #260 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #260 (line in Coconut source)
                        _coconut_match_set_name_html = _coconut_match_temp_3[0]  #260 (line in Coconut source)
                        if not _coconut_match_kwargs:  #260 (line in Coconut source)
                            _coconut_match_check_0 = True  #260 (line in Coconut source)
            if _coconut_match_check_0:  #260 (line in Coconut source)
                html = _coconut_match_set_name_html  #260 (line in Coconut source)

                return html  #260 (line in Coconut source)

        if not _coconut_match_check_0:  #261 (line in Coconut source)
            if _coconut_match_args_len == 1:  #261 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #261 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, XHTMLString):  #261 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is XHTMLString and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, XHTMLString, 'XHTMLString', 1)  #261 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #261 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_5[0]  #261 (line in Coconut source)
                        if not _coconut_match_kwargs:  #261 (line in Coconut source)
                            _coconut_match_check_0 = True  #261 (line in Coconut source)
            if _coconut_match_check_0:  #261 (line in Coconut source)
                element = _coconut_match_set_name_element  #261 (line in Coconut source)

                return _coconut_tail_call_of(show)(element)  #261 (line in Coconut source)



        if _coconut_match_check_0 is False:  #252 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def txtToString', _coconut_match_args, _coconut_match_kwargs)  #252 (line in Coconut source)




def newCategory(term: str) -> Category:  #264 (line in Coconut source)
    """
    newCategory :: Text -> Category
    -- whose label is its term
    """  #268 (line in Coconut source)
    return Category(term, catLabel=Just(term))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newCategory)  #264 (line in Coconut source)


def nullFeed(uri: str, title: TextContent, updated: str) -> Feed:  #272 (line in Coconut source)
    """
    nullFeed :: URI -> TextContent -> Date -> Feed
    """  #275 (line in Coconut source)
    return Feed(uri, title, updated)  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullFeed)  #272 (line in Coconut source)


def nullEntry(uri: str, title: TextContent, updated: str) -> Entry:  #279 (line in Coconut source)
    """
    nullEntry :: URI -> TextContent -> Date -> Entry
    """  #282 (line in Coconut source)
    return Entry(uri, title, updated)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullEntry)  #279 (line in Coconut source)


def nullGenerator(text: str) -> Generator:  #286 (line in Coconut source)
    """
    nullGenerator :: Text -> Generator
    """  #289 (line in Coconut source)
    return Generator(genText=text)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullGenerator)  #286 (line in Coconut source)


def nullLink(uri: str) -> Link:  #293 (line in Coconut source)
    """
    nullLink :: URI -> Link
    """  #296 (line in Coconut source)
    return Link(uri)  #297 (line in Coconut source)


#: nullSource :: Source
if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullLink)  #293 (line in Coconut source)


nullSource: Source = Source()  #301 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #301 (line in Coconut source)

#: nullPerson :: Person
nullPerson: Person = Person()  #304 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #304 (line in Coconut source)


__all__ = [  #307 (line in Coconut source)
    "URI",  #308 (line in Coconut source)
    "NCName",  #309 (line in Coconut source)
    "Date",  #310 (line in Coconut source)
    "MediaType",  #311 (line in Coconut source)
    "Attr",  #312 (line in Coconut source)
    "Feed",  #313 (line in Coconut source)
    "Entry",  #314 (line in Coconut source)
    "EntryContent",  #315 (line in Coconut source)
    "PlainContent",  #316 (line in Coconut source)
    "HTMLContent",  #317 (line in Coconut source)
    "XHTMLContent",  #318 (line in Coconut source)
    "MixedContent",  #319 (line in Coconut source)
    "ExternalContent",  #320 (line in Coconut source)
    "Category",  #321 (line in Coconut source)
    "Generator",  #322 (line in Coconut source)
    "Link",  #323 (line in Coconut source)
    "TextContent",  #324 (line in Coconut source)
    "TextString",  #325 (line in Coconut source)
    "HTMLString",  #326 (line in Coconut source)
    "XHTMLString",  #327 (line in Coconut source)
    "txtToString",  #328 (line in Coconut source)
    "Source",  #329 (line in Coconut source)
    "Person",  #330 (line in Coconut source)
    "InReplyTo",  #331 (line in Coconut source)
    "InReplyTotal",  #332 (line in Coconut source)
    "newCategory",  #333 (line in Coconut source)
    "nullFeed",  #334 (line in Coconut source)
    "nullEntry",  #335 (line in Coconut source)
    "nullGenerator",  #336 (line in Coconut source)
    "nullLink",  #337 (line in Coconut source)
    "nullSource",  #338 (line in Coconut source)
    "nullPerson"]  #339 (line in Coconut source)
