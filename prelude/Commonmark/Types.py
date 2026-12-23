#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x39afe2d

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Commonmark/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Commonmark.Types: what a parsed document is made of, as type classes, so that
parsing makes any type that has instances of them.

IsInline and IsBlock have functions that make a value from nothing but text
(`str_`, `code`, `codeBlock`, …), and these need to be told which type to make,
as their first argument. The ones that are given a value (`emph`, `link`,
`paragraph`, …) go by its type. The parser is told the type once:
`commonmark(Html, "input", text)`.

A type has these static methods (for IsInline, then IsBlock):

    __lineBreak__()  __softBreak__()  __inlineText__(text)  __entity__(text)
    __escapedChar__(char)  __code__(text)  __rawInline__(format, text)
    __plain__(inlines)  __paragraph__(inlines)  __heading__(level, inlines)
    __thematicBreak__()  __codeBlock__(info, text)  __rawBlock__(format, text)
    __referenceLinkDefinition__(label, target)  __listOf__(type, spacing, items)
    __ranged__(range, x)  (Rangeable)

and these methods of its values:

    __emph__()  __strong__()  __link__(target, title)  __image__(source, title)
    __blockQuote__()  __addAttributes__(attributes)  __toPlainText__()

besides those of a Monoid. What a type of inlines makes when it's in a block is
a value of the type of blocks, which can be another type.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #29 (line in Coconut source)
    import typing as T  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    try:  #29 (line in Coconut source)
        T = _coconut.typing  #29 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #29 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #29 (line in Coconut source)

from prelude.base.instances import defines  #31 (line in Coconut source)
from prelude.base.instances import method  #31 (line in Coconut source)
from prelude.base.instances import noInstance  #31 (line in Coconut source)
from prelude.Text.Parsec import SourcePos  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Text.Parsec import incSourceColumn  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Text.Parsec import incSourceLine  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Text.Parsec import initialPos  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Text.Parsec import newPos  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Text.Parsec import setSourceColumn  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Text.Parsec import setSourceLine  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Text.Parsec import setSourceName  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Text.Parsec import sourceColumn  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Text.Parsec import sourceLine  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Text.Parsec import sourceName  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Text.Parsec import updatePosChar  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Text.Parsec import updatePosString  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.base.types import Ord  #47 (line in Coconut source)
from prelude.util import deriving  #48 (line in Coconut source)


if TYPE_CHECKING:  #51 (line in Coconut source)
    Attribute = _coconut.TypeAliasType("Attribute", '(_coconut.typing.Tuple[str, str])')  # type: _coconut.typing.TypeAlias  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    Attribute = _coconut_type_alias('Attribute', '(_coconut.typing.Tuple[str, str])', _coconut.globals())  #51 (line in Coconut source)

if TYPE_CHECKING:  #52 (line in Coconut source)
    Attributes = _coconut.TypeAliasType("Attributes", 'T.Tuple[Attribute, ...]')  # type: _coconut.typing.TypeAlias  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    Attributes = _coconut_type_alias('Attributes', 'T.Tuple[Attribute, ...]', _coconut.globals())  #52 (line in Coconut source)



class Format(_coconut.typing.NamedTuple("Format", [("name", 'str')])):  #55 (line in Coconut source)
    """
    newtype Format = Format Text
    -- the name of an output format, such as "html", for text that's only
    --  meant for it. Case doesn't matter
    """  #60 (line in Coconut source)

    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('name',)  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        name: str  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #62 (line in Coconut source)
        return (isinstance)(other, Format) and self.name.casefold() == other.name.casefold()  #63 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #65 (line in Coconut source)
        return not self == other  #65 (line in Coconut source)


    def __hash__(self) -> int:  #67 (line in Coconut source)
        return hash(self.name.casefold())  #67 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #67 (line in Coconut source)

class _coconut_union_ListSpacing(_coconut.union_base):  #70 (line in Coconut source)
    """
    data ListSpacing = TightList | LooseList
    """  #73 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[TightList], _coconut.typing.Type[LooseList]], ...]]'  #70 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ListSpacing]]'  #70 (line in Coconut source)
    else:  #70 (line in Coconut source)
        _coconut_union_variants = ('TightList', 'LooseList')  #70 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ListSpacing'))(_coconut_union_ListSpacing)  #70 (line in Coconut source)
class TightList(_coconut_union_ListSpacing, _coconut.collections.namedtuple("TightList", ()), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ()  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)

class LooseList(_coconut_union_ListSpacing, _coconut.collections.namedtuple("LooseList", ()), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ()  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)



if TYPE_CHECKING:  #70 (line in Coconut source)
    ListSpacing = TightList | LooseList  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _coconut_union_ListSpacing.__union_variants__ = (TightList, LooseList)  #70 (line in Coconut source)
    _coconut_union_ListSpacing.__union__ = _coconut_union_ListSpacing  #70 (line in Coconut source)
    ListSpacing = _coconut_union_ListSpacing  #70 (line in Coconut source)

class _coconut_union_EnumeratorType(_coconut.union_base):  #78 (line in Coconut source)
    """
    data EnumeratorType = Decimal | UpperAlpha | LowerAlpha | UpperRoman | LowerRoman
    """  #81 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    if TYPE_CHECKING:  #78 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Decimal], _coconut.typing.Type[UpperAlpha], _coconut.typing.Type[LowerAlpha], _coconut.typing.Type[UpperRoman], _coconut.typing.Type[LowerRoman]], ...]]'  #78 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EnumeratorType]]'  #78 (line in Coconut source)
    else:  #78 (line in Coconut source)
        _coconut_union_variants = ('Decimal', 'UpperAlpha', 'LowerAlpha', 'UpperRoman', 'LowerRoman')  #78 (line in Coconut source)
_coconut.class_named(_coconut_py_str('EnumeratorType'))(_coconut_union_EnumeratorType)  #78 (line in Coconut source)
class Decimal(_coconut_union_EnumeratorType, _coconut.collections.namedtuple("Decimal", ()), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ()  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)

class UpperAlpha(_coconut_union_EnumeratorType, _coconut.collections.namedtuple("UpperAlpha", ()), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)

class LowerAlpha(_coconut_union_EnumeratorType, _coconut.collections.namedtuple("LowerAlpha", ()), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ()  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)

class UpperRoman(_coconut_union_EnumeratorType, _coconut.collections.namedtuple("UpperRoman", ()), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ()  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)

class LowerRoman(_coconut_union_EnumeratorType, _coconut.collections.namedtuple("LowerRoman", ()), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ()  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)



if TYPE_CHECKING:  #78 (line in Coconut source)
    EnumeratorType = Decimal | UpperAlpha | LowerAlpha | UpperRoman | LowerRoman  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    _coconut_union_EnumeratorType.__union_variants__ = (Decimal, UpperAlpha, LowerAlpha, UpperRoman, LowerRoman)  #78 (line in Coconut source)
    _coconut_union_EnumeratorType.__union__ = _coconut_union_EnumeratorType  #78 (line in Coconut source)
    EnumeratorType = _coconut_union_EnumeratorType  #78 (line in Coconut source)

class _coconut_union_DelimiterType(_coconut.union_base):  #89 (line in Coconut source)
    """
    data DelimiterType = Period | OneParen | TwoParens
    """  #92 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    if TYPE_CHECKING:  #89 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Period], _coconut.typing.Type[OneParen], _coconut.typing.Type[TwoParens]], ...]]'  #89 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DelimiterType]]'  #89 (line in Coconut source)
    else:  #89 (line in Coconut source)
        _coconut_union_variants = ('Period', 'OneParen', 'TwoParens')  #89 (line in Coconut source)
_coconut.class_named(_coconut_py_str('DelimiterType'))(_coconut_union_DelimiterType)  #89 (line in Coconut source)
class Period(_coconut_union_DelimiterType, _coconut.collections.namedtuple("Period", ()), _coconut.union_variant):  #93 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    _coconut_is_data = True  #93 (line in Coconut source)
    __match_args__ = ()  #93 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #93 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #93 (line in Coconut source)
    def __eq__(self, other):  #93 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #93 (line in Coconut source)
    def __hash__(self):  #93 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #93 (line in Coconut source)
    if not TYPE_CHECKING:  #93 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #93 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #93 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #93 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #93 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #93 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #93 (line in Coconut source)

class OneParen(_coconut_union_DelimiterType, _coconut.collections.namedtuple("OneParen", ()), _coconut.union_variant):  #94 (line in Coconut source)
    __slots__ = ()  #94 (line in Coconut source)
    _coconut_is_data = True  #94 (line in Coconut source)
    __match_args__ = ()  #94 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #94 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #94 (line in Coconut source)
    def __eq__(self, other):  #94 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #94 (line in Coconut source)
    def __hash__(self):  #94 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #94 (line in Coconut source)
    if not TYPE_CHECKING:  #94 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #94 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #94 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #94 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #94 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #94 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #94 (line in Coconut source)

class TwoParens(_coconut_union_DelimiterType, _coconut.collections.namedtuple("TwoParens", ()), _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ()  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)



if TYPE_CHECKING:  #89 (line in Coconut source)
    DelimiterType = Period | OneParen | TwoParens  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    _coconut_union_DelimiterType.__union_variants__ = (Period, OneParen, TwoParens)  #89 (line in Coconut source)
    _coconut_union_DelimiterType.__union__ = _coconut_union_DelimiterType  #89 (line in Coconut source)
    DelimiterType = _coconut_union_DelimiterType  #89 (line in Coconut source)

class _coconut_union_ListType(_coconut.union_base):  #98 (line in Coconut source)
    """
    data ListType = BulletList Char | OrderedList Int EnumeratorType DelimiterType
    """  #101 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BulletList], _coconut.typing.Type[OrderedList]], ...]]'  #98 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ListType]]'  #98 (line in Coconut source)
    else:  #98 (line in Coconut source)
        _coconut_union_variants = ('BulletList', 'OrderedList')  #98 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ListType'))(_coconut_union_ListType)  #98 (line in Coconut source)
class BulletList(_coconut_union_ListType, _coconut.typing.NamedTuple("BulletList", [("bullet", 'str')]), _coconut.union_variant):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('bullet',)  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        bullet: str  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bullet,) = _coconut.data_field_getters(1)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bullet',))  #102 (line in Coconut source)
class OrderedList(_coconut_union_ListType, _coconut.typing.NamedTuple("OrderedList", [("start", 'int'), ("enumerator", 'EnumeratorType'), ("delimiter", 'DelimiterType')]), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('start', 'enumerator', 'delimiter')  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        start: int  #103 (line in Coconut source)
        enumerator: EnumeratorType  #103 (line in Coconut source)
        delimiter: DelimiterType  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, enumerator, delimiter,) = _coconut.data_field_getters(3)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'enumerator', 'delimiter'))  #103 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    ListType = BulletList | OrderedList  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    _coconut_union_ListType.__union_variants__ = (BulletList, OrderedList)  #98 (line in Coconut source)
    _coconut_union_ListType.__union__ = _coconut_union_ListType  #98 (line in Coconut source)
    ListType = _coconut_union_ListType  #98 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def _of_type(cls_name: str, name: str, tp: T.Any) -> T.Any:  #106 (line in Coconut source)
    if (defines)(tp, name):  #107 (line in Coconut source)
        return _coconut_tail_call_of(method)(tp, name)  #107 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)(cls_name, tp)  #107 (line in Coconut source)


# IsInline:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_type)  #106 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def lineBreak(tp: T.Any) -> T.Any:  #113 (line in Coconut source)
    """
    lineBreak :: IsInline a => a
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__lineBreak__", tp))()  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineBreak)  #113 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def softBreak(tp: T.Any) -> T.Any:  #120 (line in Coconut source)
    """
    softBreak :: IsInline a => a
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__softBreak__", tp))()  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(softBreak)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def noContent(tp: T.Any) -> T.Any:  #127 (line in Coconut source)
    """
    mempty :: Monoid a => a
    -- of this type (this one isn't in Haskell's)
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("Monoid", "__mempty__", tp))()  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noContent)  #127 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def str_(tp: T.Any, text: str) -> T.Any:  #135 (line in Coconut source)
    """
    str :: IsInline a => Text -> a
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__inlineText__", tp))(text)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(str_)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def entity(tp: T.Any, text: str) -> T.Any:  #142 (line in Coconut source)
    """
    entity :: IsInline a => Text -> a
    -- an entity, as it was written: "&copy;"
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__entity__", tp))(text)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entity)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def escapedChar(tp: T.Any, char: str) -> T.Any:  #150 (line in Coconut source)
    """
    escapedChar :: IsInline a => Char -> a
    -- a character that had a backslash
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__escapedChar__", tp))(char)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapedChar)  #150 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def code(tp: T.Any, text: str) -> T.Any:  #158 (line in Coconut source)
    """
    code :: IsInline a => Text -> a
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__code__", tp))(text)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(code)  #158 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def rawInline(tp: T.Any, form: Format, text: str) -> T.Any:  #165 (line in Coconut source)
    """
    rawInline :: IsInline a => Format -> Text -> a
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__rawInline__", tp))(form, text)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawInline)  #165 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #172 (line in Coconut source)

@_coconut_tco  #172 (line in Coconut source)
def emph(x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #172 (line in Coconut source)
    """
    emph :: IsInline a => a -> a
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__emph__", x))()  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emph)  #172 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def strong(x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #179 (line in Coconut source)
    """
    strong :: IsInline a => a -> a
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__strong__", x))()  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strong)  #179 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def link(target: str, title: str, description: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #186 (line in Coconut source)
    """
    link :: IsInline a => Text -> Text -> a -> a
    -- from a destination, a title, and what to show
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__link__", description))(target, title)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link)  #186 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def image(source: str, title: str, description: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #194 (line in Coconut source)
    """
    image :: IsInline a => Text -> Text -> a -> a
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__image__", description))(source, title)  #198 (line in Coconut source)


# IsBlock:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(image)  #194 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def paragraph(tp: T.Any, inlines: T.Any) -> T.Any:  #204 (line in Coconut source)
    """
    paragraph :: IsBlock il b => il -> b
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__paragraph__", tp))(inlines)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paragraph)  #204 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def plain(tp: T.Any, inlines: T.Any) -> T.Any:  #211 (line in Coconut source)
    """
    plain :: IsBlock il b => il -> b
    -- a paragraph in a list without blank lines
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__plain__", tp))(inlines)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plain)  #211 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def heading(tp: T.Any, level: int, inlines: T.Any) -> T.Any:  #219 (line in Coconut source)
    """
    heading :: IsBlock il b => Int -> il -> b
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__heading__", tp))(level, inlines)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heading)  #219 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def thematicBreak(tp: T.Any) -> T.Any:  #226 (line in Coconut source)
    """
    thematicBreak :: IsBlock il b => b
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__thematicBreak__", tp))()  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thematicBreak)  #226 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #233 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def blockQuote(blocks: _coconut_typevar_B_0) -> _coconut_typevar_B_0:  #233 (line in Coconut source)
    """
    blockQuote :: IsBlock il b => b -> b
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__blockQuote__", blocks))()  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blockQuote)  #233 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def codeBlock(tp: T.Any, info: str, text: str) -> T.Any:  #240 (line in Coconut source)
    """
    codeBlock :: IsBlock il b => Text -> Text -> b
    -- from what's after the fence (such as a language), and the code
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__codeBlock__", tp))(info, text)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(codeBlock)  #240 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def rawBlock(tp: T.Any, form: Format, text: str) -> T.Any:  #248 (line in Coconut source)
    """
    rawBlock :: IsBlock il b => Format -> Text -> b
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__rawBlock__", tp))(form, text)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawBlock)  #248 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def referenceLinkDefinition(tp: T.Any, name: str, target: (_coconut.typing.Tuple[str, str])) -> T.Any:  #255 (line in Coconut source)
    """
    referenceLinkDefinition :: IsBlock il b => Text -> (Text, Text) -> b
    -- from a label, and its destination and title
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__referenceLinkDefinition__", tp))(name, target)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(referenceLinkDefinition)  #255 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def list_(tp: T.Any, listType: ListType, spacing: ListSpacing, items: T.List[T.Any]) -> T.Any:  #263 (line in Coconut source)
    """
    list :: IsBlock il b => ListType -> ListSpacing -> [b] -> b
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__listOf__", tp))(listType, spacing, items)  #267 (line in Coconut source)


# Where things are:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_)  #263 (line in Coconut source)


def _consolidate(xs: T.Tuple[T.Any, ...], ys: T.Tuple[T.Any, ...]) -> T.Tuple[T.Any, ...]:  #273 (line in Coconut source)
    return (*xs[:-1], (xs[-1][0], ys[0][1]), *ys[1:]) if xs and ys and xs[-1][1] == ys[0][0] else xs + ys  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_consolidate)  #273 (line in Coconut source)


class SourceRange(_coconut.typing.NamedTuple("SourceRange", [("unSourceRange", 'T.Tuple[(_coconut.typing.Tuple[SourcePos, SourcePos]), ...]')])):  #277 (line in Coconut source)
    """
    newtype SourceRange = SourceRange { unSourceRange :: [(SourcePos, SourcePos)] }
    -- where something is in the source, which can be several places (the lines
    --  of a block quote's paragraph, without the quote's own signs). As a
    --  string, "1:1-2:1;3:3-4:1"
    """  #283 (line in Coconut source)

    __slots__ = ()  #277 (line in Coconut source)
    _coconut_is_data = True  #277 (line in Coconut source)
    __match_args__ = ('unSourceRange',)  #277 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #277 (line in Coconut source)
    def __eq__(self, other):  #277 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #277 (line in Coconut source)
    def __hash__(self):  #277 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #277 (line in Coconut source)
    if not TYPE_CHECKING:  #277 (line in Coconut source)
        unSourceRange: T.Tuple[(_coconut.typing.Tuple[SourcePos, SourcePos]), ...]  #277 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #277 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #277 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #277 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #277 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #277 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSourceRange,) = _coconut.data_field_getters(1)  #277 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #277 (line in Coconut source)

    def __mappend__(self, other: SourceRange) -> SourceRange:  #285 (line in Coconut source)
        return SourceRange(_consolidate(self.unSourceRange, other.unSourceRange))  #286 (line in Coconut source)


    @staticmethod  #288 (line in Coconut source)
    def __mempty__() -> SourceRange:  #289 (line in Coconut source)
        return SourceRange(())  #289 (line in Coconut source)


    @_coconut_tco  #291 (line in Coconut source)
    def __str__(self) -> str:  #291 (line in Coconut source)
        return _coconut_tail_call_of(prettyRange)(self)  #291 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSourceRange',))  #291 (line in Coconut source)

def _pretty_ranges(ranges: _coconut.typing.Iterable[(_coconut.typing.Tuple[SourcePos, SourcePos])], name: str) -> _coconut.typing.Iterable[str]:  #294 (line in Coconut source)
    """Each range, with the names of sources that aren't the one before."""  #295 (line in Coconut source)
    places = list(ranges)  #296 (line in Coconut source)

    def shown(before: str, pos: SourcePos) -> str:  #298 (line in Coconut source)
        return f"{('' if pos.sourceName == before else pos.sourceName + '@')}{pos.sourceLine}:{pos.sourceColumn}"  #299 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown, None, lambda: {"str": lambda: str, "SourcePos": lambda: SourcePos})  #298 (line in Coconut source)


    return (  #301 (line in Coconut source)
        shown(before, start) + "-" + shown(start.sourceName, end)  #302 (line in Coconut source)
        for before, (start, end) in zip(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: [name,], lambda: (end.sourceName for _, end in places)))), places))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pretty_ranges)  #294 (line in Coconut source)


def prettyRange(ranges: SourceRange) -> str:  #307 (line in Coconut source)
    """
    prettyRange :: SourceRange -> String
    """  #310 (line in Coconut source)
    return ";".join(_pretty_ranges(ranges.unSourceRange, ""))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyRange)  #307 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def ranged(tp: T.Any, positions: SourceRange, x: T.Any) -> T.Any:  #314 (line in Coconut source)
    """
    ranged :: Rangeable a => SourceRange -> a -> a
    -- x, for a type that keeps where things are, or else x itself
    """  #318 (line in Coconut source)
    if (defines)(tp, "__ranged__"):  #319 (line in Coconut source)
        return _coconut_tail_call_of(method(tp, "__ranged__"))(positions, x)  #319 (line in Coconut source)
    return x  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ranged)  #314 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #322 (line in Coconut source)

@_coconut_tco  #322 (line in Coconut source)
def addAttributes(attributes: _coconut.typing.Sequence[Attribute], x: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #322 (line in Coconut source)
    """
    addAttributes :: HasAttributes a => Attributes -> a -> a
    """  #325 (line in Coconut source)
    if attributes:  #326 (line in Coconut source)
        return _coconut_tail_call_of(_of_type("HasAttributes", "__addAttributes__", x))(attributes)  #326 (line in Coconut source)
    return x  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addAttributes)  #322 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def toPlainText(x: T.Any) -> str:  #329 (line in Coconut source)
    """
    toPlainText :: ToPlainText a => a -> Text
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("ToPlainText", "__toPlainText__", x))()  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPlainText)  #329 (line in Coconut source)


deriving(Ord)(ListSpacing)  #336 (line in Coconut source)
deriving(Ord)(EnumeratorType)  #337 (line in Coconut source)
deriving(Ord)(DelimiterType)  #338 (line in Coconut source)
deriving(Ord)(ListType)  #339 (line in Coconut source)


__all__ = [  #342 (line in Coconut source)
    "Format",  #343 (line in Coconut source)
    "ListSpacing",  #344 (line in Coconut source)
    "EnumeratorType",  #345 (line in Coconut source)
    "DelimiterType",  #346 (line in Coconut source)
    "ListType",  #347 (line in Coconut source)
    "lineBreak",  #348 (line in Coconut source)
    "softBreak",  #349 (line in Coconut source)
    "noContent",  #350 (line in Coconut source)
    "str_",  #351 (line in Coconut source)
    "entity",  #352 (line in Coconut source)
    "escapedChar",  #353 (line in Coconut source)
    "code",  #354 (line in Coconut source)
    "rawInline",  #355 (line in Coconut source)
    "emph",  #356 (line in Coconut source)
    "strong",  #357 (line in Coconut source)
    "link",  #358 (line in Coconut source)
    "image",  #359 (line in Coconut source)
    "paragraph",  #360 (line in Coconut source)
    "plain",  #361 (line in Coconut source)
    "heading",  #362 (line in Coconut source)
    "thematicBreak",  #363 (line in Coconut source)
    "blockQuote",  #364 (line in Coconut source)
    "codeBlock",  #365 (line in Coconut source)
    "rawBlock",  #366 (line in Coconut source)
    "referenceLinkDefinition",  #367 (line in Coconut source)
    "list_",  #368 (line in Coconut source)
    "SourceRange",  #369 (line in Coconut source)
    "prettyRange",  #370 (line in Coconut source)
    "ranged",  #371 (line in Coconut source)
    "addAttributes",  #372 (line in Coconut source)
    "toPlainText",  #373 (line in Coconut source)
    "Attribute",  #374 (line in Coconut source)
    "Attributes",  #375 (line in Coconut source)
    "TightList",  #376 (line in Coconut source)
    "LooseList",  #377 (line in Coconut source)
    "Decimal",  #378 (line in Coconut source)
    "UpperAlpha",  #379 (line in Coconut source)
    "LowerAlpha",  #380 (line in Coconut source)
    "UpperRoman",  #381 (line in Coconut source)
    "LowerRoman",  #382 (line in Coconut source)
    "Period",  #383 (line in Coconut source)
    "OneParen",  #384 (line in Coconut source)
    "TwoParens",  #385 (line in Coconut source)
    "BulletList",  #386 (line in Coconut source)
    "OrderedList"]  #387 (line in Coconut source)
