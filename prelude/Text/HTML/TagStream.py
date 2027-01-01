#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5a13b189

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/HTML/TagStream.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.HTML.TagStream (from the html-conduit package): the tags, the text, and
the comments of HTML, one after another, whether or not it's valid.

    list(tokens("<p class=x>1 &lt; 2<br>"))
    # [TagOpen("p", {"class": "x"}, False), Text("1 < 2"), TagOpen("br", {}, False)]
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



import html as _html  #9 (line in Coconut source)
import html.entities as _entities  #10 (line in Coconut source)
import re as _re  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)

from prelude.Data.Conduit import Conduit  #14 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import _transduce  #15 (line in Coconut source)
from prelude.Text.XML.Stream.Parse import _stepping  #16 (line in Coconut source)


class _coconut_union_Token(_coconut.union_base):  #19 (line in Coconut source)
    """
    data Token
        = TagOpen Text (Map Text Text) Bool  -- whether it's closed too, with a />
        | TagClose Text
        | Text Text
        | Comment Text
        | Special Text Text  -- <!DOCTYPE html> is Special "DOCTYPE" "html"
        | Incomplete Text    -- a tag that doesn't end, and so everything after it
    """  #28 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    if TYPE_CHECKING:  #19 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TagOpen], _coconut.typing.Type[TagClose], _coconut.typing.Type[Text], _coconut.typing.Type[Comment], _coconut.typing.Type[Special], _coconut.typing.Type[Incomplete]], ...]]'  #19 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Token]]'  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        _coconut_union_variants = ('TagOpen', 'TagClose', 'Text', 'Comment', 'Special', 'Incomplete')  #19 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Token = _coconut.class_named(_coconut_py_str('Token'))(_coconut_union_Token)  #19 (line in Coconut source)
class TagOpen(_coconut_union_Token, _coconut.NamedTuple("TagOpen", [("name", 'str'), ("attributes", 'T.Mapping[str, str]'), ("closed", 'bool')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('name', 'attributes', 'closed')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        name: str  #29 (line in Coconut source)
        attributes: T.Mapping[str, str]  #29 (line in Coconut source)
        closed: bool  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, attributes, closed,) = _coconut.data_field_getters(3)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'attributes', 'closed'))  #29 (line in Coconut source)
class TagClose(_coconut_union_Token, _coconut.NamedTuple("TagClose", [("name", 'str')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('name',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        name: str  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #30 (line in Coconut source)
class Text(_coconut_union_Token, _coconut.NamedTuple("Text", [("text", 'str')]), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('text',)  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        text: str  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #31 (line in Coconut source)
class Comment(_coconut_union_Token, _coconut.NamedTuple("Comment", [("text", 'str')]), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('text',)  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        text: str  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #32 (line in Coconut source)
class Special(_coconut_union_Token, _coconut.NamedTuple("Special", [("name", 'str'), ("text", 'str')]), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('name', 'text')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        name: str  #33 (line in Coconut source)
        text: str  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, text,) = _coconut.data_field_getters(2)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'text'))  #33 (line in Coconut source)
class Incomplete(_coconut_union_Token, _coconut.NamedTuple("Incomplete", [("text", 'str')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('text',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        text: str  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #34 (line in Coconut source)


# Entities:


if TYPE_CHECKING:  #19 (line in Coconut source)
    Token: _coconut.typing.TypeAlias = TagOpen | TagClose | Text | Comment | Special | Incomplete  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_union_Token.__union_variants__ = (TagOpen, TagClose, Text, Comment, Special, Incomplete)  #19 (line in Coconut source)
    _coconut_union_Token.__union__ = _coconut_union_Token  #19 (line in Coconut source)
    Token = _coconut_union_Token  #19 (line in Coconut source)

_entity = _re.compile(  #40 (line in Coconut source)
    "&(#[0-9]+|#[xX][0-9a-fA-F]+|[A-Za-z][A-Za-z0-9]*)(;|(?![=A-Za-z0-9]))")  #41 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def _decode_entity(found: _re.Match[str]) -> str:  #45 (line in Coconut source)
    # (the entities that can go without a ; are in html5 without it as well)
    if found[1].startswith("#"):  #49 (line in Coconut source)
        return _coconut_tail_call_of(_html.unescape)(found[0])  #48 (line in Coconut source)
    return _coconut_tail_call_of(_entities.html5.get)(found[1] + found[2], found[0])  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_entity)  #45 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def _decode(text: str) -> str:  #54 (line in Coconut source)
    if "&" in text:  #55 (line in Coconut source)
        return _coconut_tail_call_of(_entity.sub)(_decode_entity, text)  #55 (line in Coconut source)
    return text  #55 (line in Coconut source)


# Tokens:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #54 (line in Coconut source)


_quoted = r"""(?:"((?:[^"\\]|\\.)*)"|'((?:[^'\\]|\\.)*)')"""  #62 (line in Coconut source)
_attribute = _re.compile(  #63 (line in Coconut source)
    fr"""\s*(?!/?>)(?:{_quoted}|([^\s>"'][^/>=\s]*))(?:\s*=\s*(?:{_quoted}|(?!["'])([^>\s]*))|(?!\s*=))""",  #64 (line in Coconut source)
    _re.DOTALL)  #65 (line in Coconut source)
_name = _re.compile(r"<([^<>/\s]*)")  #67 (line in Coconut source)
_tag_end = _re.compile(r"\s*(/?)>")  #68 (line in Coconut source)
_close = _re.compile("</([^>]*)>")  #69 (line in Coconut source)
_comment = _re.compile("<!--(.*?)-->", _re.DOTALL)  #70 (line in Coconut source)
_special = _re.compile(r"<!([^\s>-][^>\s]*)\s*([^>]*)>")  #71 (line in Coconut source)

# (everything in these up to their end tag is text, without entities)
_raw_ends = {  #74 (line in Coconut source)
    name: _re.compile(fr"</{name}\s*>", _re.IGNORECASE) for name in ("script", "style")}  #75 (line in Coconut source)


def _tokenize(unread: str, chunk: _coconut.typing.Optional[str]) -> (_coconut.typing.Tuple[str, _coconut.typing.Iterable[Token]]):  #79 (line in Coconut source)
    """The tokens that are complete, or everything if there isn't any more."""  #80 (line in Coconut source)
    text = unread + (chunk or "")  #81 (line in Coconut source)
    at, found = _tokens_from(text, chunk is None, 0, ())  #82 (line in Coconut source)
    return (text[at:], reversed(list(unfold(lambda cell: cell or None, found))))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokenize)  #79 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _tokens_from(text: str, ended: bool, at: int, found: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #86 (line in Coconut source)
    """Where the first token that isn't complete begins, and those before that, last first."""  #87 (line in Coconut source)
    while True:  #86 (line in Coconut source)
        if at == len(text):  #88 (line in Coconut source)
            return (at, found)  #89 (line in Coconut source)
        token, after = _token_at(text, ended, at)  #90 (line in Coconut source)
        if token is None:  #91 (line in Coconut source)
            return (at, found)  #92 (line in Coconut source)
        if ((_coconut.isinstance)(  #93 (line in Coconut source)
            token, TagOpen)  #94 (line in Coconut source)
            and not token.closed  #95 (line in Coconut source)
            and token.name.lower() in _raw_ends):  #96 (line in Coconut source)
            end = _raw_ends[token.name.lower()].search(text, after)  #98 (line in Coconut source)
            if end is None and not ended:  #99 (line in Coconut source)
                return (at, found)  #100 (line in Coconut source)
            inside, next_at = (  #101 (line in Coconut source)
                (text[after:], len(text))  #102 (line in Coconut source)
                if end is None  #103 (line in Coconut source)
                else (text[after:end.start()], end.end()))  #104 (line in Coconut source)
            with_text = (Text(inside), (token, found)) if inside else (token, found)  #106 (line in Coconut source)
            try:  #107 (line in Coconut source)
                _coconut_tre_check_0 = _tokens_from is _coconut_recursive_func_0  #107 (line in Coconut source)
            except _coconut.NameError:  #107 (line in Coconut source)
                _coconut_tre_check_0 = False  #107 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #107 (line in Coconut source)
                (text, ended, at, found,) = (text, ended, next_at, (TagClose(token.name), with_text),)  #107 (line in Coconut source)
                continue  #107 (line in Coconut source)
            else:  #107 (line in Coconut source)
                return _coconut_tail_call_of(_tokens_from)(text, ended, next_at, (TagClose(token.name), with_text))  #107 (line in Coconut source)

        try:  #108 (line in Coconut source)
            _coconut_tre_check_0 = _tokens_from is _coconut_recursive_func_0  #108 (line in Coconut source)
        except _coconut.NameError:  #108 (line in Coconut source)
            _coconut_tre_check_0 = False  #108 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #108 (line in Coconut source)
            (text, ended, at, found,) = (text, ended, after, (token, found),)  #108 (line in Coconut source)
            continue  #108 (line in Coconut source)
        else:  #108 (line in Coconut source)
            return _coconut_tail_call_of(_tokens_from)(text, ended, after, (token, found))  #108 (line in Coconut source)
        return None  #86 (line in Coconut source)


_coconut_recursive_func_0 = _tokens_from  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tokens_from)  #86 (line in Coconut source)


def _token_at(text: str, ended: bool, at: int) -> (_coconut.typing.Tuple[_coconut.typing.Optional[Token], int]):  #111 (line in Coconut source)
    if text[at] != "<":  #112 (line in Coconut source)
        end = text.find("<", at)  #113 (line in Coconut source)
        return (  #114 (line in Coconut source)
            (Text(_decode(text[at:end])), end) if end != -1  #115 (line in Coconut source)
            else (Text(_decode(text[at:])), len(text)) if ended  #116 (line in Coconut source)
            else (None, at))  #117 (line in Coconut source)
    token, after = (  #119 (line in Coconut source)
        _simple(_close, lambda name: TagClose(name.strip()), text, at)  #120 (line in Coconut source)
        if text.startswith("</", at)  #121 (line in Coconut source)
        else _simple(_comment, Comment, text, at) if text.startswith("<!--", at)  #122 (line in Coconut source)
        else _simple(_special, Special, text, at) if text.startswith("<!", at)  #123 (line in Coconut source)
        else _tag(text, at))  #124 (line in Coconut source)
    return (  #126 (line in Coconut source)
        (Incomplete(text[at:]), len(text)) if token is None and ended else (token, after))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_token_at)  #111 (line in Coconut source)


def _simple(  #131 (line in Coconut source)
    pattern: _re.Pattern[str],  #132 (line in Coconut source)
    make: _coconut.typing.Callable[..., Token],  #133 (line in Coconut source)
    text: str,  #134 (line in Coconut source)
    at: int) -> (  #135 (line in Coconut source)
    _coconut.typing.Tuple[_coconut.typing.Optional[Token], int]):  #136 (line in Coconut source)
    found = pattern.match(text, at)  #137 (line in Coconut source)
    return (None, at) if found is None else (make(*found.groups()), found.end())  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_simple)  #131 (line in Coconut source)


def _tag(text: str, at: int) -> (_coconut.typing.Tuple[_coconut.typing.Optional[Token], int]):  #141 (line in Coconut source)
    name = _name.match(text, at)  #142 (line in Coconut source)
    assert name is not None, TYPE_CHECKING or _coconut_assert_msg('name is not None', 'name', name)  #143 (line in Coconut source)
    attributes, end = _attributes(text, name.end(), {})  #144 (line in Coconut source)
    return (  #145 (line in Coconut source)
        (None, at)  #146 (line in Coconut source)
        if end is None  #147 (line in Coconut source)
        else (TagOpen(name[1], attributes, end[1] == "/"), end.end()))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tag)  #141 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _attributes(  #152 (line in Coconut source)
    text: str,  #153 (line in Coconut source)
    at: int,  #154 (line in Coconut source)
    found: T.Dict[str, str]) -> (  #155 (line in Coconut source)
    _coconut.typing.Tuple[T.Dict[str, str], _coconut.typing.Optional[_re.Match[str]]]):  #156 (line in Coconut source)
    """A tag's attributes, and its end, if it has one."""  #157 (line in Coconut source)
    while True:  #152 (line in Coconut source)
        attribute = _attribute.match(text, at)  #158 (line in Coconut source)
        if attribute is None:  #159 (line in Coconut source)
            return (found, _tag_end.match(text, at))  #160 (line in Coconut source)
        double, single, plain, double_value, single_value, value = attribute.groups()  #161 (line in Coconut source)
        key = _unescaped(double, single) if plain is None else plain  #162 (line in Coconut source)
        value_text = _unescaped(double_value, single_value) if value is None else value  #163 (line in Coconut source)
        # (of attributes with the same name, the first one counts)
        try:  #165 (line in Coconut source)
            _coconut_tre_check_0 = _attributes is _coconut_recursive_func_1  #165 (line in Coconut source)
        except _coconut.NameError:  #165 (line in Coconut source)
            _coconut_tre_check_0 = False  #165 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #165 (line in Coconut source)
            (text, at, found,) = (  #165 (line in Coconut source)
                text,  #166 (line in Coconut source)
                attribute.end(),  #167 (line in Coconut source)
                found if key in found else {**found, key: _decode(value_text)},)  #168 (line in Coconut source)
            continue  #165 (line in Coconut source)
        else:  #165 (line in Coconut source)
            return _coconut_tail_call_of(_attributes)(  #165 (line in Coconut source)
                text,  #166 (line in Coconut source)
                attribute.end(),  #167 (line in Coconut source)
                found if key in found else {**found, key: _decode(value_text)})  #168 (line in Coconut source)
        return None  #152 (line in Coconut source)


_coconut_recursive_func_1 = _attributes  #152 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attributes)  #152 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _unescaped(double: _coconut.typing.Optional[str], single: _coconut.typing.Optional[str]) -> str:  #172 (line in Coconut source)
    return _coconut_tail_call_of(_re.sub)(  #172 (line in Coconut source)
        r"\\(.)", r"\1", double or single or "", flags=_re.DOTALL)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unescaped)  #172 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def tokens(text: str) -> _coconut.typing.Iterable[Token]:  #177 (line in Coconut source)
    """
    tokens :: Text -> [Token]
    -- (not in Haskell's) of HTML that's all there
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(_transduce)(_tokenize, "", [text,])  #182 (line in Coconut source)


#: tokenStream :: Monad m => ConduitT Text Token m ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokens)  #177 (line in Coconut source)


tokenStream: Conduit[str, Token] = _stepping(_tokenize, "")  #186 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #186 (line in Coconut source)


__all__ = [  #189 (line in Coconut source)
    "Token",  #190 (line in Coconut source)
    "tokens",  #191 (line in Coconut source)
    "tokenStream",  #192 (line in Coconut source)
    "TagOpen",  #193 (line in Coconut source)
    "TagClose",  #194 (line in Coconut source)
    "Text",  #195 (line in Coconut source)
    "Comment",  #196 (line in Coconut source)
    "Special",  #197 (line in Coconut source)
    "Incomplete"]  #198 (line in Coconut source)
