#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x346513ce

# Compiled with Coconut version 3.4.0-post_dev138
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
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #29 (line in Coconut source)
    import typing as T  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    try:  #29 (line in Coconut source)
        T = _coconut.typing  #29 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #29 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #29 (line in Coconut source)

from prelude.base.deriving import deriving  #31 (line in Coconut source)
from prelude.base.deriving import Ord  #31 (line in Coconut source)
from prelude.base.instances import defines  #32 (line in Coconut source)
from prelude.base.instances import method  #32 (line in Coconut source)
from prelude.base.instances import noInstance  #32 (line in Coconut source)
from prelude.Text.Parsec import SourcePos  #33 (line in Coconut source)
from prelude.Text.Parsec import incSourceColumn  #33 (line in Coconut source)
from prelude.Text.Parsec import incSourceLine  #33 (line in Coconut source)
from prelude.Text.Parsec import initialPos  #33 (line in Coconut source)
from prelude.Text.Parsec import newPos  #33 (line in Coconut source)
from prelude.Text.Parsec import setSourceColumn  #33 (line in Coconut source)
from prelude.Text.Parsec import setSourceLine  #33 (line in Coconut source)
from prelude.Text.Parsec import setSourceName  #33 (line in Coconut source)
from prelude.Text.Parsec import sourceColumn  #33 (line in Coconut source)
from prelude.Text.Parsec import sourceLine  #33 (line in Coconut source)
from prelude.Text.Parsec import sourceName  #33 (line in Coconut source)
from prelude.Text.Parsec import updatePosChar  #33 (line in Coconut source)
from prelude.Text.Parsec import updatePosString  #33 (line in Coconut source)


if TYPE_CHECKING:  #50 (line in Coconut source)
    Attribute = _coconut.TypeAliasType("Attribute", '(_coconut.typing.Tuple[str, str])')  # type: _coconut.typing.TypeAlias  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    Attribute = _coconut_type_alias('Attribute', '(_coconut.typing.Tuple[str, str])', _coconut.globals())  #50 (line in Coconut source)

if TYPE_CHECKING:  #51 (line in Coconut source)
    Attributes = _coconut.TypeAliasType("Attributes", 'T.Tuple[Attribute, ...]')  # type: _coconut.typing.TypeAlias  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    Attributes = _coconut_type_alias('Attributes', 'T.Tuple[Attribute, ...]', _coconut.globals())  #51 (line in Coconut source)



class Format(_coconut.NamedTuple("Format", [("name", 'str')])):  #54 (line in Coconut source)
    """
    newtype Format = Format Text
    -- the name of an output format, such as "html", for text that's only
    --  meant for it. Case doesn't matter
    """  #59 (line in Coconut source)

    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('name',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        name: str  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #61 (line in Coconut source)
        return (_coconut.isinstance)(other, Format) and self.name.casefold() == other.name.casefold()  #62 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #64 (line in Coconut source)
        return not self == other  #64 (line in Coconut source)


    def __hash__(self) -> int:  #66 (line in Coconut source)
        return hash(self.name.casefold())  #66 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #66 (line in Coconut source)

@deriving(Ord)  #69 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ListSpacing'))  #70 (line in Coconut source)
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
class TightList(_coconut_union_ListSpacing, _coconut.collections.namedtuple("TightList", ()), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ()  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)



if TYPE_CHECKING:  #70 (line in Coconut source)
    ListSpacing: _coconut.typing.TypeAlias = TightList | LooseList  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _coconut_union_ListSpacing.__union_variants__ = (TightList, LooseList)  #70 (line in Coconut source)
    _coconut_union_ListSpacing.__union__ = _coconut_union_ListSpacing  #70 (line in Coconut source)
    ListSpacing = _coconut_union_ListSpacing  #70 (line in Coconut source)

@deriving(Ord)  #78 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('EnumeratorType'))  #79 (line in Coconut source)
class _coconut_union_EnumeratorType(_coconut.union_base):  #79 (line in Coconut source)
    """
    data EnumeratorType = Decimal | UpperAlpha | LowerAlpha | UpperRoman | LowerRoman
    """  #82 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    if TYPE_CHECKING:  #79 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Decimal], _coconut.typing.Type[UpperAlpha], _coconut.typing.Type[LowerAlpha], _coconut.typing.Type[UpperRoman], _coconut.typing.Type[LowerRoman]], ...]]'  #79 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_EnumeratorType]]'  #79 (line in Coconut source)
    else:  #79 (line in Coconut source)
        _coconut_union_variants = ('Decimal', 'UpperAlpha', 'LowerAlpha', 'UpperRoman', 'LowerRoman')  #79 (line in Coconut source)
class Decimal(_coconut_union_EnumeratorType, _coconut.collections.namedtuple("Decimal", ()), _coconut.union_variant):  #83 (line in Coconut source)
    __slots__ = ()  #83 (line in Coconut source)
    _coconut_is_data = True  #83 (line in Coconut source)
    __match_args__ = ()  #83 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #83 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #83 (line in Coconut source)
    def __eq__(self, other):  #83 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #83 (line in Coconut source)
    def __hash__(self):  #83 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #83 (line in Coconut source)
    if not TYPE_CHECKING:  #83 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #83 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #83 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #83 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #83 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #83 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #83 (line in Coconut source)

class UpperAlpha(_coconut_union_EnumeratorType, _coconut.collections.namedtuple("UpperAlpha", ()), _coconut.union_variant):  #84 (line in Coconut source)
    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ()  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)

class LowerAlpha(_coconut_union_EnumeratorType, _coconut.collections.namedtuple("LowerAlpha", ()), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ()  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)

class UpperRoman(_coconut_union_EnumeratorType, _coconut.collections.namedtuple("UpperRoman", ()), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ()  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)

class LowerRoman(_coconut_union_EnumeratorType, _coconut.collections.namedtuple("LowerRoman", ()), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ()  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)



if TYPE_CHECKING:  #79 (line in Coconut source)
    EnumeratorType: _coconut.typing.TypeAlias = Decimal | UpperAlpha | LowerAlpha | UpperRoman | LowerRoman  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    _coconut_union_EnumeratorType.__union_variants__ = (Decimal, UpperAlpha, LowerAlpha, UpperRoman, LowerRoman)  #79 (line in Coconut source)
    _coconut_union_EnumeratorType.__union__ = _coconut_union_EnumeratorType  #79 (line in Coconut source)
    EnumeratorType = _coconut_union_EnumeratorType  #79 (line in Coconut source)

@deriving(Ord)  #90 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('DelimiterType'))  #91 (line in Coconut source)
class _coconut_union_DelimiterType(_coconut.union_base):  #91 (line in Coconut source)
    """
    data DelimiterType = Period | OneParen | TwoParens
    """  #94 (line in Coconut source)
    __slots__ = ()  #91 (line in Coconut source)
    if TYPE_CHECKING:  #91 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Period], _coconut.typing.Type[OneParen], _coconut.typing.Type[TwoParens]], ...]]'  #91 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DelimiterType]]'  #91 (line in Coconut source)
    else:  #91 (line in Coconut source)
        _coconut_union_variants = ('Period', 'OneParen', 'TwoParens')  #91 (line in Coconut source)
class Period(_coconut_union_DelimiterType, _coconut.collections.namedtuple("Period", ()), _coconut.union_variant):  #95 (line in Coconut source)
    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ()  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)

class OneParen(_coconut_union_DelimiterType, _coconut.collections.namedtuple("OneParen", ()), _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ()  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)

class TwoParens(_coconut_union_DelimiterType, _coconut.collections.namedtuple("TwoParens", ()), _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ()  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)



if TYPE_CHECKING:  #91 (line in Coconut source)
    DelimiterType: _coconut.typing.TypeAlias = Period | OneParen | TwoParens  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    _coconut_union_DelimiterType.__union_variants__ = (Period, OneParen, TwoParens)  #91 (line in Coconut source)
    _coconut_union_DelimiterType.__union__ = _coconut_union_DelimiterType  #91 (line in Coconut source)
    DelimiterType = _coconut_union_DelimiterType  #91 (line in Coconut source)

@deriving(Ord)  #100 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ListType'))  #101 (line in Coconut source)
class _coconut_union_ListType(_coconut.union_base):  #101 (line in Coconut source)
    """
    data ListType = BulletList Char | OrderedList Int EnumeratorType DelimiterType
    """  #104 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    if TYPE_CHECKING:  #101 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[BulletList], _coconut.typing.Type[OrderedList]], ...]]'  #101 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ListType]]'  #101 (line in Coconut source)
    else:  #101 (line in Coconut source)
        _coconut_union_variants = ('BulletList', 'OrderedList')  #101 (line in Coconut source)
class BulletList(_coconut_union_ListType, _coconut.NamedTuple("BulletList", [("bullet", 'str')]), _coconut.union_variant):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('bullet',)  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        bullet: str  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bullet,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bullet',))  #105 (line in Coconut source)
class OrderedList(_coconut_union_ListType, _coconut.NamedTuple("OrderedList", [("start", 'int'), ("enumerator", 'EnumeratorType'), ("delimiter", 'DelimiterType')]), _coconut.union_variant):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('start', 'enumerator', 'delimiter')  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        start: int  #106 (line in Coconut source)
        enumerator: EnumeratorType  #106 (line in Coconut source)
        delimiter: DelimiterType  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, enumerator, delimiter,) = _coconut.data_field_getters(3)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'enumerator', 'delimiter'))  #106 (line in Coconut source)


if TYPE_CHECKING:  #101 (line in Coconut source)
    ListType: _coconut.typing.TypeAlias = BulletList | OrderedList  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    _coconut_union_ListType.__union_variants__ = (BulletList, OrderedList)  #101 (line in Coconut source)
    _coconut_union_ListType.__union__ = _coconut_union_ListType  #101 (line in Coconut source)
    ListType = _coconut_union_ListType  #101 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def _of_type(cls_name: str, name: str, tp: T.Any) -> T.Any:  #109 (line in Coconut source)
    if (defines)(tp, name):  #110 (line in Coconut source)
        return _coconut_tail_call_of(method)(tp, name)  #110 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)(cls_name, tp)  #110 (line in Coconut source)


# IsInline:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of_type)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def lineBreak(tp: T.Any) -> T.Any:  #116 (line in Coconut source)
    """
    lineBreak :: IsInline a => a
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__lineBreak__", tp))()  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lineBreak)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def softBreak(tp: T.Any) -> T.Any:  #123 (line in Coconut source)
    """
    softBreak :: IsInline a => a
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__softBreak__", tp))()  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(softBreak)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def noContent(tp: T.Any) -> T.Any:  #130 (line in Coconut source)
    """
    mempty :: Monoid a => a
    -- of this type (this one isn't in Haskell's)
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("Monoid", "__mempty__", tp))()  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noContent)  #130 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def str_(tp: T.Any, text: str) -> T.Any:  #138 (line in Coconut source)
    """
    str :: IsInline a => Text -> a
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__inlineText__", tp))(text)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(str_)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def entity(tp: T.Any, text: str) -> T.Any:  #145 (line in Coconut source)
    """
    entity :: IsInline a => Text -> a
    -- an entity, as it was written: "&copy;"
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__entity__", tp))(text)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(entity)  #145 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def escapedChar(tp: T.Any, char: str) -> T.Any:  #153 (line in Coconut source)
    """
    escapedChar :: IsInline a => Char -> a
    -- a character that had a backslash
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__escapedChar__", tp))(char)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapedChar)  #153 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def code(tp: T.Any, text: str) -> T.Any:  #161 (line in Coconut source)
    """
    code :: IsInline a => Text -> a
    """  #164 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__code__", tp))(text)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(code)  #161 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def rawInline(tp: T.Any, form: Format, text: str) -> T.Any:  #168 (line in Coconut source)
    """
    rawInline :: IsInline a => Format -> Text -> a
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__rawInline__", tp))(form, text)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawInline)  #168 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def emph(x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #175 (line in Coconut source)
    """
    emph :: IsInline a => a -> a
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__emph__", x))()  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emph)  #175 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #182 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def strong(x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #182 (line in Coconut source)
    """
    strong :: IsInline a => a -> a
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__strong__", x))()  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strong)  #182 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #193 (line in Coconut source)
def link(target: str, title: str, description: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #189 (line in Coconut source)
    """
    link :: IsInline a => Text -> Text -> a -> a
    -- from a destination, a title, and what to show
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__link__", description))(target, title)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link)  #189 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #197 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def image(source: str, title: str, description: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #197 (line in Coconut source)
    """
    image :: IsInline a => Text -> Text -> a -> a
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsInline", "__image__", description))(source, title)  #201 (line in Coconut source)


# IsBlock:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(image)  #197 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def paragraph(tp: T.Any, inlines: T.Any) -> T.Any:  #207 (line in Coconut source)
    """
    paragraph :: IsBlock il b => il -> b
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__paragraph__", tp))(inlines)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(paragraph)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def plain(tp: T.Any, inlines: T.Any) -> T.Any:  #214 (line in Coconut source)
    """
    plain :: IsBlock il b => il -> b
    -- a paragraph in a list without blank lines
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__plain__", tp))(inlines)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plain)  #214 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def heading(tp: T.Any, level: int, inlines: T.Any) -> T.Any:  #222 (line in Coconut source)
    """
    heading :: IsBlock il b => Int -> il -> b
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__heading__", tp))(level, inlines)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(heading)  #222 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def thematicBreak(tp: T.Any) -> T.Any:  #229 (line in Coconut source)
    """
    thematicBreak :: IsBlock il b => b
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__thematicBreak__", tp))()  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thematicBreak)  #229 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def blockQuote(blocks: _coconut_typevar_B_0) -> _coconut_typevar_B_0:  #236 (line in Coconut source)
    """
    blockQuote :: IsBlock il b => b -> b
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__blockQuote__", blocks))()  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blockQuote)  #236 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def codeBlock(tp: T.Any, info: str, text: str) -> T.Any:  #243 (line in Coconut source)
    """
    codeBlock :: IsBlock il b => Text -> Text -> b
    -- from what's after the fence (such as a language), and the code
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__codeBlock__", tp))(info, text)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(codeBlock)  #243 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def rawBlock(tp: T.Any, form: Format, text: str) -> T.Any:  #251 (line in Coconut source)
    """
    rawBlock :: IsBlock il b => Format -> Text -> b
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__rawBlock__", tp))(form, text)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawBlock)  #251 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def referenceLinkDefinition(tp: T.Any, name: str, target: (_coconut.typing.Tuple[str, str])) -> T.Any:  #258 (line in Coconut source)
    """
    referenceLinkDefinition :: IsBlock il b => Text -> (Text, Text) -> b
    -- from a label, and its destination and title
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__referenceLinkDefinition__", tp))(name, target)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(referenceLinkDefinition)  #258 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def list_(  #266 (line in Coconut source)
    tp: T.Any,  #267 (line in Coconut source)
    listType: ListType,  #268 (line in Coconut source)
    spacing: ListSpacing,  #269 (line in Coconut source)
    items: T.List[T.Any]  #270 (line in Coconut source)
    ) -> T.Any:  #271 (line in Coconut source)
    """
    list :: IsBlock il b => ListType -> ListSpacing -> [b] -> b
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("IsBlock", "__listOf__", tp))(listType, spacing, items)  #275 (line in Coconut source)


# Where things are:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list_)  #266 (line in Coconut source)


def _consolidate(  #281 (line in Coconut source)
    xs: T.Tuple[T.Any, ...],  #282 (line in Coconut source)
    ys: T.Tuple[T.Any, ...]  #283 (line in Coconut source)
    ) -> T.Tuple[T.Any, ...]:  #284 (line in Coconut source)
    return (  #285 (line in Coconut source)
        (*xs[:-1], (xs[-1][0], ys[0][1]), *ys[1:])  #286 (line in Coconut source)
        if xs and ys and xs[-1][1] == ys[0][0]  #287 (line in Coconut source)
        else xs + ys)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_consolidate)  #281 (line in Coconut source)


class SourceRange(_coconut.NamedTuple("SourceRange", [("unSourceRange", 'T.Tuple[(_coconut.typing.Tuple[SourcePos, SourcePos]), ...]')])):  #292 (line in Coconut source)
    """
    newtype SourceRange = SourceRange { unSourceRange :: [(SourcePos, SourcePos)] }
    -- where something is in the source, which can be several places (the lines
    --  of a block quote's paragraph, without the quote's own signs). As a
    --  string, "1:1-2:1;3:3-4:1"
    """  #298 (line in Coconut source)

    __slots__ = ()  #292 (line in Coconut source)
    _coconut_is_data = True  #292 (line in Coconut source)
    __match_args__ = ('unSourceRange',)  #292 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #292 (line in Coconut source)
    def __eq__(self, other):  #292 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #292 (line in Coconut source)
    def __hash__(self):  #292 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #292 (line in Coconut source)
    if not TYPE_CHECKING:  #292 (line in Coconut source)
        unSourceRange: T.Tuple[(_coconut.typing.Tuple[SourcePos, SourcePos]), ...]  #292 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #292 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #292 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #292 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #292 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #292 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unSourceRange,) = _coconut.data_field_getters(1)  #292 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #292 (line in Coconut source)

    def __mappend__(self, other: SourceRange) -> SourceRange:  #300 (line in Coconut source)
        return SourceRange(_consolidate(self.unSourceRange, other.unSourceRange))  #301 (line in Coconut source)


    @staticmethod  #303 (line in Coconut source)
    def __mempty__() -> SourceRange:  #304 (line in Coconut source)
        return SourceRange(())  #304 (line in Coconut source)


    @_coconut_tco  #306 (line in Coconut source)
    def __str__(self) -> str:  #306 (line in Coconut source)
        return _coconut_tail_call_of(prettyRange)(self)  #306 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unSourceRange',))  #306 (line in Coconut source)

def _pretty_ranges(ranges: _coconut.typing.Iterable[(_coconut.typing.Tuple[SourcePos, SourcePos])], name: str) -> _coconut.typing.Iterable[str]:  #309 (line in Coconut source)
    """Each range, with the names of sources that aren't the one before."""  #310 (line in Coconut source)
    places = list(ranges)  #311 (line in Coconut source)

    def shown(before: str, pos: SourcePos) -> str:  #313 (line in Coconut source)
        return f"{('' if pos.sourceName == before else pos.sourceName + '@')}{pos.sourceLine}:{pos.sourceColumn}"  #314 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown, None, lambda: {"str": lambda: str, "SourcePos": lambda: SourcePos})  #313 (line in Coconut source)


    return (  #316 (line in Coconut source)
        shown(before, start) + "-" + shown(start.sourceName, end)  #317 (line in Coconut source)
        for before,  #318 (line in Coconut source)
        (start, end) in zip(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [name,], lambda: (end.sourceName for _, end in places)))), places))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pretty_ranges)  #309 (line in Coconut source)


def prettyRange(ranges: SourceRange) -> str:  #323 (line in Coconut source)
    """
    prettyRange :: SourceRange -> String
    """  #326 (line in Coconut source)
    return ";".join(_pretty_ranges(ranges.unSourceRange, ""))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prettyRange)  #323 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def ranged(tp: T.Any, positions: SourceRange, x: T.Any) -> T.Any:  #330 (line in Coconut source)
    """
    ranged :: Rangeable a => SourceRange -> a -> a
    -- x, for a type that keeps where things are, or else x itself
    """  #334 (line in Coconut source)
    if (defines)(tp, "__ranged__"):  #335 (line in Coconut source)
        return _coconut_tail_call_of(method(tp, "__ranged__"))(positions, x)  #335 (line in Coconut source)
    return x  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ranged)  #330 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #338 (line in Coconut source)

@_coconut_tco  #341 (line in Coconut source)
def addAttributes(attributes: _coconut.typing.Sequence[Attribute], x: _coconut_typevar_A_4) -> _coconut_typevar_A_4:  #338 (line in Coconut source)
    """
    addAttributes :: HasAttributes a => Attributes -> a -> a
    """  #341 (line in Coconut source)
    if attributes:  #342 (line in Coconut source)
        return _coconut_tail_call_of(_of_type("HasAttributes", "__addAttributes__", x))(attributes)  #342 (line in Coconut source)
    return x  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addAttributes)  #338 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def toPlainText(x: T.Any) -> str:  #345 (line in Coconut source)
    """
    toPlainText :: ToPlainText a => a -> Text
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(_of_type("ToPlainText", "__toPlainText__", x))()  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPlainText)  #345 (line in Coconut source)


__all__ = [  #352 (line in Coconut source)
    "Format",  #353 (line in Coconut source)
    "ListSpacing",  #354 (line in Coconut source)
    "EnumeratorType",  #355 (line in Coconut source)
    "DelimiterType",  #356 (line in Coconut source)
    "ListType",  #357 (line in Coconut source)
    "lineBreak",  #358 (line in Coconut source)
    "softBreak",  #359 (line in Coconut source)
    "noContent",  #360 (line in Coconut source)
    "str_",  #361 (line in Coconut source)
    "entity",  #362 (line in Coconut source)
    "escapedChar",  #363 (line in Coconut source)
    "code",  #364 (line in Coconut source)
    "rawInline",  #365 (line in Coconut source)
    "emph",  #366 (line in Coconut source)
    "strong",  #367 (line in Coconut source)
    "link",  #368 (line in Coconut source)
    "image",  #369 (line in Coconut source)
    "paragraph",  #370 (line in Coconut source)
    "plain",  #371 (line in Coconut source)
    "heading",  #372 (line in Coconut source)
    "thematicBreak",  #373 (line in Coconut source)
    "blockQuote",  #374 (line in Coconut source)
    "codeBlock",  #375 (line in Coconut source)
    "rawBlock",  #376 (line in Coconut source)
    "referenceLinkDefinition",  #377 (line in Coconut source)
    "list_",  #378 (line in Coconut source)
    "SourceRange",  #379 (line in Coconut source)
    "prettyRange",  #380 (line in Coconut source)
    "ranged",  #381 (line in Coconut source)
    "addAttributes",  #382 (line in Coconut source)
    "toPlainText",  #383 (line in Coconut source)
    "Attribute",  #384 (line in Coconut source)
    "Attributes",  #385 (line in Coconut source)
    "TightList",  #386 (line in Coconut source)
    "LooseList",  #387 (line in Coconut source)
    "Decimal",  #388 (line in Coconut source)
    "UpperAlpha",  #389 (line in Coconut source)
    "LowerAlpha",  #390 (line in Coconut source)
    "UpperRoman",  #391 (line in Coconut source)
    "LowerRoman",  #392 (line in Coconut source)
    "Period",  #393 (line in Coconut source)
    "OneParen",  #394 (line in Coconut source)
    "TwoParens",  #395 (line in Coconut source)
    "BulletList",  #396 (line in Coconut source)
    "OrderedList",  #397 (line in Coconut source)
    "updatePosString",  #398 (line in Coconut source)
    "updatePosChar",  #399 (line in Coconut source)
    "sourceName",  #400 (line in Coconut source)
    "sourceLine",  #401 (line in Coconut source)
    "sourceColumn",  #402 (line in Coconut source)
    "setSourceName",  #403 (line in Coconut source)
    "setSourceLine",  #404 (line in Coconut source)
    "setSourceColumn",  #405 (line in Coconut source)
    "newPos",  #406 (line in Coconut source)
    "initialPos",  #407 (line in Coconut source)
    "incSourceLine",  #408 (line in Coconut source)
    "incSourceColumn"]  #409 (line in Coconut source)
