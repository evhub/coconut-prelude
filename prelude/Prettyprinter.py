#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd5f63868

# Compiled with Coconut version 3.3.1-post_dev8
# This file was compiled from ../prelude-source/Prettyprinter.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Prettyprinter (the prettyprinter package): Wadler/Leijen-style pretty
printing.

A Doc describes a set of layouts; group(doc) lets doc go on one line when
it fits, and the layout algorithm picks the best layout for a page width:

    import prelude.Prettyprinter as P

    def application(name, args) = P.pretty(name) <> P.align(P.tupled(map(P.pretty, args)))

    doc = application("frobnicate", ["an argument", "another argument", "a third"])
    str(doc)  # 'frobnicate(an argument, another argument, a third)'
    P.renderString(P.layoutPretty(P.LayoutOptions(P.AvailablePerLine(30, 1.0)), doc))
    # frobnicate( an argument
    #           , another argument
    #           , a third )

str(doc) renders with the default options (80 columns), and so does
show(doc). Docs combine with mappend (<>), with +, or with the (<+>)
operator, which puts a space between them, and strings combine with
docs as if they were pretty(string), as with OverloadedStrings.
pretty(x) uses the __pretty__ method if x has one.

The layout engine is an interpreter over an explicit stack, so documents
of any depth lay out without recursion. group is a node evaluated in flat
or break mode (as in Wadler's paper) rather than an eagerly flattened
copy, which gives the same layouts.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev8', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



import builtins as _builtins  #31 (line in Coconut source)
import math as _math  #32 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    import typing as T  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    try:  #33 (line in Coconut source)
        T = _coconut.typing  #33 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #33 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #33 (line in Coconut source)

from prelude.base.types import Just  #35 (line in Coconut source)
from prelude.base.types import nothing  #35 (line in Coconut source)
from prelude.base.show import show  #36 (line in Coconut source)
from prelude.base.io import IO  #37 (line in Coconut source)
from prelude.base.io import putStr  #37 (line in Coconut source)
from prelude.base.classes import _is_plain_tuple  #38 (line in Coconut source)


# Docs:


class _coconut_case_data_Doc(_coconut.case_data):  #44 (line in Coconut source)
    """
    data Doc ann
    """  #47 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)

    @_coconut_tco  #62 (line in Coconut source)
    def __mappend__(self: Doc, other: T.Any) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)
        return _coconut_tail_call(_Cat, self, _doc(other))  #62 (line in Coconut source)



    @staticmethod  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def __mempty__() -> Doc:  #65 (line in Coconut source)
        return _coconut_tail_call(_Empty)  #65 (line in Coconut source)



    @_coconut_tco  # type: ignore[override]  #67 (line in Coconut source)
    def __add__(self: Doc, other: T.Any) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  # type: ignore[override]  #67 (line in Coconut source)
        return _coconut_tail_call(_Cat, self, _doc(other))  # type: ignore[override]  #67 (line in Coconut source)



    @_coconut_tco  #69 (line in Coconut source)
    def __radd__(self: Doc, other: T.Any) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #69 (line in Coconut source)
        return _coconut_tail_call(_Cat, _doc(other), self)  #69 (line in Coconut source)



    @_coconut_tco  #71 (line in Coconut source)
    def __fmap__(self: Doc, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Doc:  # pyright: ignore[reportGeneralTypeIssues]  #71 (line in Coconut source)
        return _coconut_tail_call(reAnnotate, func, self)  #71 (line in Coconut source)



    @_coconut_tco  #73 (line in Coconut source)
    def __str__(self: Doc) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #73 (line in Coconut source)
        return _coconut_tail_call(renderString, layoutPretty(defaultLayoutOptions, self))  #73 (line in Coconut source)



    def __show__(self: Doc) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #75 (line in Coconut source)
        return str(self)  #75 (line in Coconut source)



_coconut_case_data_Doc.__name__ = _coconut_case_data_Doc.__qualname__ = _coconut_py_str('Doc')  #44 (line in Coconut source)
class _Fail(_coconut_case_data_Doc, _coconut.collections.namedtuple("_Fail", ()), _coconut.case_data_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)

class _Empty(_coconut_case_data_Doc, _coconut.collections.namedtuple("_Empty", ()), _coconut.case_data_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ()  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)

class _Text(_coconut_case_data_Doc, _coconut.typing.NamedTuple("_Text", [("text", 'str')]), _coconut.case_data_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('text',)  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class _Line(_coconut_case_data_Doc, _coconut.collections.namedtuple("_Line", ()), _coconut.case_data_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class _FlatAlt(_coconut_case_data_Doc, _coconut.typing.NamedTuple("_FlatAlt", [("default", 'T.Any'), ("flat", 'T.Any')]), _coconut.case_data_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('default', 'flat')  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (default, flat,) = _coconut.data_field_getters(2)  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class _Cat(_coconut_case_data_Doc, _coconut.typing.NamedTuple("_Cat", [("left", 'T.Any'), ("right", 'T.Any')]), _coconut.case_data_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('left', 'right')  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class _Nest(_coconut_case_data_Doc, _coconut.typing.NamedTuple("_Nest", [("indent", 'int'), ("doc", 'T.Any')]), _coconut.case_data_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('indent', 'doc')  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent, doc,) = _coconut.data_field_getters(2)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class _Union(_coconut_case_data_Doc, _coconut.typing.NamedTuple("_Union", [("flat", 'T.Any'), ("broken", 'T.Any')]), _coconut.case_data_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('flat', 'broken')  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (flat, broken,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class _Column(_coconut_case_data_Doc, _coconut.typing.NamedTuple("_Column", [("func", '_coconut.typing.Callable[[int], T.Any]')]), _coconut.case_data_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('func',)  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)

class _Nesting(_coconut_case_data_Doc, _coconut.typing.NamedTuple("_Nesting", [("func", '_coconut.typing.Callable[[int], T.Any]')]), _coconut.case_data_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('func',)  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

class _WithPageWidth(_coconut_case_data_Doc, _coconut.typing.NamedTuple("_WithPageWidth", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.case_data_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('func',)  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)

class _Annotated(_coconut_case_data_Doc, _coconut.typing.NamedTuple("_Annotated", [("ann", 'T.Any'), ("doc", 'T.Any')]), _coconut.case_data_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('ann', 'doc')  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann, doc,) = _coconut.data_field_getters(2)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)

class _Alter(_coconut_case_data_Doc, _coconut.typing.NamedTuple("_Alter", [("func", '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]]'), ("doc", 'T.Any')]), _coconut.case_data_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('func', 'doc')  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, doc,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    Doc = _Fail | _Empty | _Text | _Line | _FlatAlt | _Cat | _Nest | _Union | _Column | _Nesting | _WithPageWidth | _Annotated | _Alter  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    Doc = _coconut_case_data_Doc  #44 (line in Coconut source)

@_coconut_tco  #78 (line in Coconut source)
def _doc(x: T.Any) -> Doc:  #78 (line in Coconut source)
    if (isinstance)(x, Doc):  #78 (line in Coconut source)
        return x  #78 (line in Coconut source)
    return _coconut_tail_call(pretty, x)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_doc)  #78 (line in Coconut source)


def _cat(*docs: T.Any) -> Doc:  #81 (line in Coconut source)
    return ((reduce)(_Cat, (map)(_doc, docs)))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cat)  #81 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def _text(s: str) -> Doc:  #88 (line in Coconut source)
    if s:  #88 (line in Coconut source)
        return _coconut_tail_call(_Text, s)  #88 (line in Coconut source)
    return _coconut_tail_call(_Empty)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #88 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def pretty(x: T.Any) -> Doc:  #91 (line in Coconut source)
    """
    pretty :: Pretty a => a -> Doc ann
    -- strs (split into lines), numbers, bools, None as (), lists (with
    --  list), tuples (with tupled), Maybe (Nothing is emptyDoc), and Docs;
    --  overridden by the __pretty__ method
    """  #97 (line in Coconut source)
    while True:  #91 (line in Coconut source)
        if (hasattr)(x, "__pretty__"):  #98 (line in Coconut source)
            return _coconut_tail_call(x.__pretty__)  #99 (line in Coconut source)
        if (isinstance)(x, Doc):  #100 (line in Coconut source)
            return x  #101 (line in Coconut source)
        _coconut_case_match_to_0 = x  #102 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #103 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, str):  #103 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_self_match(str, _coconut_case_match_to_0)  # type: _coconut.bool  #103 (line in Coconut source)
            _coconut_case_match_check_0 = True  #103 (line in Coconut source)
        if _coconut_case_match_check_0:  #103 (line in Coconut source)
            _coconut_case_match_check_0 = False  #103 (line in Coconut source)
            if not _coconut_case_match_check_0:  #103 (line in Coconut source)
                if _coconut_match_temp_0:  #103 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #103 (line in Coconut source)

            if not _coconut_case_match_check_0:  #103 (line in Coconut source)
                if not _coconut_match_temp_0:  #103 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut.getattr(str, '__match_args__', ())  # type: _coconut.typing.Any  #103 (line in Coconut source)
                    if not _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple):  #103 (line in Coconut source)
                        raise _coconut.TypeError("str.__match_args__ must be a tuple")  #103 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_1) < 0:  #103 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'str' only supports %s)" % (_coconut.len(_coconut_match_temp_1),))  #103 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #103 (line in Coconut source)


        if _coconut_case_match_check_0 is True:  #103 (line in Coconut source)
            return _coconut_tail_call((vsep), (map)(_text, x.split("\n")))  #104 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #109 (line in Coconut source)
            _coconut_case_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_case_match_check_0:  #109 (line in Coconut source)
                _coconut_case_match_check_0 = False  #109 (line in Coconut source)
                if not _coconut_case_match_check_0:  #109 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, bool):  #109 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_self_match(bool, _coconut_case_match_to_0)  # type: _coconut.bool  #109 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #109 (line in Coconut source)
                    if _coconut_case_match_check_0:  #109 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #109 (line in Coconut source)
                        if not _coconut_case_match_check_0:  #109 (line in Coconut source)
                            if _coconut_match_temp_2:  #109 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #109 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #109 (line in Coconut source)
                            if not _coconut_match_temp_2:  #109 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut.getattr(bool, '__match_args__', ())  # type: _coconut.typing.Any  #109 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple):  #109 (line in Coconut source)
                                    raise _coconut.TypeError("bool.__match_args__ must be a tuple")  #109 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_3) < 0:  #109 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'bool' only supports %s)" % (_coconut.len(_coconut_match_temp_3),))  #109 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #109 (line in Coconut source)



                if not _coconut_case_match_check_0:  #109 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, int):  #109 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_self_match(int, _coconut_case_match_to_0)  # type: _coconut.bool  #109 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #109 (line in Coconut source)
                    if _coconut_case_match_check_0:  #109 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #109 (line in Coconut source)
                        if not _coconut_case_match_check_0:  #109 (line in Coconut source)
                            if _coconut_match_temp_4:  #109 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #109 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #109 (line in Coconut source)
                            if not _coconut_match_temp_4:  #109 (line in Coconut source)
                                _coconut_match_temp_5 = _coconut.getattr(int, '__match_args__', ())  # type: _coconut.typing.Any  #109 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple):  #109 (line in Coconut source)
                                    raise _coconut.TypeError("int.__match_args__ must be a tuple")  #109 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_5) < 0:  #109 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'int' only supports %s)" % (_coconut.len(_coconut_match_temp_5),))  #109 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #109 (line in Coconut source)



                if not _coconut_case_match_check_0:  #109 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, float):  #109 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_self_match(float, _coconut_case_match_to_0)  # type: _coconut.bool  #109 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #109 (line in Coconut source)
                    if _coconut_case_match_check_0:  #109 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #109 (line in Coconut source)
                        if not _coconut_case_match_check_0:  #109 (line in Coconut source)
                            if _coconut_match_temp_6:  #109 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #109 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #109 (line in Coconut source)
                            if not _coconut_match_temp_6:  #109 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut.getattr(float, '__match_args__', ())  # type: _coconut.typing.Any  #109 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple):  #109 (line in Coconut source)
                                    raise _coconut.TypeError("float.__match_args__ must be a tuple")  #109 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_7) < 0:  #109 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'float' only supports %s)" % (_coconut.len(_coconut_match_temp_7),))  #109 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #109 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #109 (line in Coconut source)
                return _coconut_tail_call(_Text, show(x))  #110 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #111 (line in Coconut source)
            if _coconut_case_match_to_0 is None:  #111 (line in Coconut source)
                _coconut_case_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #111 (line in Coconut source)
                return _coconut_tail_call(_Text, "()")  #112 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #113 (line in Coconut source)
            if TYPE_CHECKING:  #113 (line in Coconut source)
                y = _coconut_sentinel  #113 (line in Coconut source)
            _coconut_match_temp_8 = Just  #113 (line in Coconut source)
            _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_8, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_8)  #113 (line in Coconut source)
            _coconut_case_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_case_match_check_0:  #113 (line in Coconut source)
                _coconut_case_match_check_0 = False  #113 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #113 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #113 (line in Coconut source)
                    if (_coconut_match_temp_9) and (_coconut.isinstance(_coconut_case_match_to_0, Just)):  #113 (line in Coconut source)
                        if TYPE_CHECKING:  #113 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_case_match_to_0  #113 (line in Coconut source)
                        else:  #113 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_tuple_getitem(_coconut_case_match_to_0, _coconut_all_fields)  #113 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_10) >= 1:  #113 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_10[0]  #113 (line in Coconut source)
                            _coconut_match_temp_11 = (_coconut.len(_coconut_match_temp_10) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_10) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_temp_10[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_match_temp_10) == 1  #113 (line in Coconut source)
                            if _coconut_match_temp_11:  #113 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #113 (line in Coconut source)
                    if _coconut_case_match_check_0:  #113 (line in Coconut source)
                        if _coconut_match_set_name_y is not _coconut_sentinel:  #113 (line in Coconut source)
                            y = _coconut_match_set_name_y  #113 (line in Coconut source)

                if not _coconut_case_match_check_0:  #113 (line in Coconut source)
                    if (not _coconut_match_temp_9) and (_coconut.isinstance(_coconut_case_match_to_0, Just)):  #113 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_self_match(Just, _coconut_case_match_to_0)  # type: _coconut.bool  #113 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #113 (line in Coconut source)
                    if _coconut_case_match_check_0:  #113 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #113 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #113 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #113 (line in Coconut source)
                            if _coconut_match_temp_12:  #113 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_case_match_to_0  #113 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #113 (line in Coconut source)
                            if _coconut_case_match_check_0:  #113 (line in Coconut source)
                                if _coconut_match_set_name_y is not _coconut_sentinel:  #113 (line in Coconut source)
                                    y = _coconut_match_set_name_y  #113 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #113 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_sentinel  #113 (line in Coconut source)
                            if not _coconut_match_temp_12:  #113 (line in Coconut source)
                                _coconut_match_temp_13 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #113 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple):  #113 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #113 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_13) < 1:  #113 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_13),))  #113 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_13[0], _coconut_sentinel)  #113 (line in Coconut source)
                                if _coconut_match_temp_14 is not _coconut_sentinel:  #113 (line in Coconut source)
                                    _coconut_match_set_name_y = _coconut_match_temp_14  #113 (line in Coconut source)
                                    _coconut_case_match_check_0 = True  #113 (line in Coconut source)
                            if _coconut_case_match_check_0:  #113 (line in Coconut source)
                                if _coconut_match_set_name_y is not _coconut_sentinel:  #113 (line in Coconut source)
                                    y = _coconut_match_set_name_y  #113 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #113 (line in Coconut source)
                try:  #114 (line in Coconut source)
                    _coconut_tre_check_0 = pretty is _coconut_recursive_func_0  #114 (line in Coconut source)
                except _coconut.NameError:  #114 (line in Coconut source)
                    _coconut_tre_check_0 = False  #114 (line in Coconut source)
                if _coconut_tre_check_0:  #114 (line in Coconut source)
                    (x,) = (y,)  #114 (line in Coconut source)
                    continue  #114 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    return _coconut_tail_call(pretty, y)  #114 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #115 (line in Coconut source)
            _coconut_case_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_case_match_check_0 and not (x == nothing):  #115 (line in Coconut source)
                _coconut_case_match_check_0 = False  #115 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #115 (line in Coconut source)
                if TYPE_CHECKING:  #115 (line in Coconut source)
                    assert x == nothing  #115 (line in Coconut source)
                return _coconut_tail_call(_Empty)  #116 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #117 (line in Coconut source)
            _coconut_case_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_case_match_check_0 and not (_is_plain_tuple(x)):  #117 (line in Coconut source)
                _coconut_case_match_check_0 = False  #117 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #117 (line in Coconut source)
                if TYPE_CHECKING:  #117 (line in Coconut source)
                    assert _is_plain_tuple(x)  #117 (line in Coconut source)
                return _coconut_tail_call((tupled), (map)(pretty, x))  #118 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #123 (line in Coconut source)
            _coconut_match_temp_15 = _builtins.list  #123 (line in Coconut source)
            _coconut_match_temp_16 = _coconut.getattr(_coconut_match_temp_15, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_15)  #123 (line in Coconut source)
            _coconut_case_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_case_match_check_0:  #123 (line in Coconut source)
                _coconut_case_match_check_0 = False  #123 (line in Coconut source)
                if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #123 (line in Coconut source)
                    if (_coconut_match_temp_16) and (_coconut.isinstance(_coconut_case_match_to_0, _builtins.list)):  #123 (line in Coconut source)
                        _coconut_match_temp_17 = (_coconut_tuple_len(_coconut_case_match_to_0) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_0) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_0, i) == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_0) == 0  #123 (line in Coconut source)
                        if _coconut_match_temp_17:  #123 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #123 (line in Coconut source)

                if not _coconut_case_match_check_0:  #123 (line in Coconut source)
                    if (not _coconut_match_temp_16) and (_coconut.isinstance(_coconut_case_match_to_0, _builtins.list)):  #123 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_self_match(_builtins.list, _coconut_case_match_to_0)  # type: _coconut.bool  #123 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #123 (line in Coconut source)
                    if _coconut_case_match_check_0:  #123 (line in Coconut source)
                        _coconut_case_match_check_0 = False  #123 (line in Coconut source)
                        if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #123 (line in Coconut source)
                            if _coconut_match_temp_18:  #123 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #123 (line in Coconut source)

                        if not _coconut_case_match_check_0:  #123 (line in Coconut source)
                            if not _coconut_match_temp_18:  #123 (line in Coconut source)
                                _coconut_match_temp_19 = _coconut.getattr(_builtins.list, '__match_args__', ())  # type: _coconut.typing.Any  #123 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_19, _coconut.tuple):  #123 (line in Coconut source)
                                    raise _coconut.TypeError("_builtins.list.__match_args__ must be a tuple")  #123 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_19) < 0:  #123 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_builtins.list' only supports %s)" % (_coconut.len(_coconut_match_temp_19),))  #123 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #123 (line in Coconut source)




            if _coconut_case_match_check_0 is True:  #123 (line in Coconut source)
                return _coconut_tail_call((align), (list)((map)(pretty, x)))  #124 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #130 (line in Coconut source)
            raise TypeError("no Pretty instance for {_coconut_format_0}".format(_coconut_format_0=(type(x).__name__)))  #131 (line in Coconut source)
        return None  #91 (line in Coconut source)

_coconut_recursive_func_0 = pretty  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pretty)  #91 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def viaShow(x: T.Any) -> Doc:  #134 (line in Coconut source)
    """
    viaShow :: Show a => a -> Doc ann
    """  #137 (line in Coconut source)
    return _coconut_tail_call(pretty, show(x))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viaShow)  #134 (line in Coconut source)


unsafeViaShow = viaShow  #141 (line in Coconut source)

#: emptyDoc :: Doc ann
emptyDoc: Doc = _Empty()  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)

#: hardline :: Doc ann
#: -- a line break that is never flattened
hardline: Doc = _Line()  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)

#: line :: Doc ann
#: -- a line break, or a space when flattened
line: Doc = _FlatAlt(_Line(), _Text(" "))  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)

#: line' :: Doc ann
#: -- a line break, or nothing when flattened
line_: Doc = _FlatAlt(_Line(), _Empty())  #156 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #156 (line in Coconut source)

#: softline :: Doc ann
#: -- a space if the rest fits on the line, else a line break
softline: Doc = _Union(_Text(" "), _Line())  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)

#: softline' :: Doc ann
softline_: Doc = _Union(_Empty(), _Line())  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def group(doc: T.Any) -> Doc:  #166 (line in Coconut source)
    """
    group :: Doc ann -> Doc ann
    -- doc on one line (flattened) if it fits, else doc as is
    """  #170 (line in Coconut source)
    return _coconut_tail_call(_Union, _doc(doc), _doc(doc))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #166 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def flatAlt(default: T.Any, flat: T.Any) -> Doc:  #174 (line in Coconut source)
    """
    flatAlt :: Doc ann -> Doc ann -> Doc ann
    -- default, or flat when flattened by group
    """  #178 (line in Coconut source)
    return _coconut_tail_call(_FlatAlt, _doc(default), _doc(flat))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatAlt)  #174 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def nest(i: int, doc: T.Any) -> Doc:  #182 (line in Coconut source)
    """
    nest :: Int -> Doc ann -> Doc ann
    -- doc with its line breaks indented by i more
    """  #186 (line in Coconut source)
    if i == 0:  #187 (line in Coconut source)
        return _coconut_tail_call(_doc, doc)  #187 (line in Coconut source)
    return _coconut_tail_call(_Nest, i, _doc(doc))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nest)  #182 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def column(func: _coconut.typing.Callable[[int], T.Any]) -> Doc:  #190 (line in Coconut source)
    """
    column :: (Int -> Doc ann) -> Doc ann
    -- the doc for the current column
    """  #194 (line in Coconut source)
    return _coconut_tail_call(_Column, _coconut_base_compose(func, (_doc, 0, False)))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(column)  #190 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def nesting(func: _coconut.typing.Callable[[int], T.Any]) -> Doc:  #198 (line in Coconut source)
    """
    nesting :: (Int -> Doc ann) -> Doc ann
    -- the doc for the current nesting level
    """  #202 (line in Coconut source)
    return _coconut_tail_call(_Nesting, _coconut_base_compose(func, (_doc, 0, False)))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nesting)  #198 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def pageWidth(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Doc:  #206 (line in Coconut source)
    """
    pageWidth :: (PageWidth -> Doc ann) -> Doc ann
    """  #209 (line in Coconut source)
    return _coconut_tail_call(_WithPageWidth, _coconut_base_compose(func, (_doc, 0, False)))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pageWidth)  #206 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def align(doc: T.Any) -> Doc:  #213 (line in Coconut source)
    """
    align :: Doc ann -> Doc ann
    -- doc with its nesting level set to the current column
    """  #217 (line in Coconut source)
    return _coconut_tail_call(column, lambda k: nesting(lambda i: nest(k - i, doc)))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(align)  #213 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def hang(i: int, doc: T.Any) -> Doc:  #221 (line in Coconut source)
    """
    hang :: Int -> Doc ann -> Doc ann
    -- doc aligned, with every line but the first indented by i
    """  #225 (line in Coconut source)
    return _coconut_tail_call(align, nest(i, doc))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hang)  #221 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def indent(i: int, doc: T.Any) -> Doc:  #229 (line in Coconut source)
    """
    indent :: Int -> Doc ann -> Doc ann
    -- doc indented by i, starting at the current column
    """  #233 (line in Coconut source)
    return _coconut_tail_call(hang, i, _cat(spaces(i), doc))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indent)  #229 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def spaces(n: int) -> Doc:  #237 (line in Coconut source)
    """
    -- (the prettyprinter Util's spaces) n spaces
    """  #240 (line in Coconut source)
    return _coconut_tail_call(_text, " " * n)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spaces)  #237 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def width(doc: T.Any, func: _coconut.typing.Callable[[int], T.Any]) -> Doc:  #244 (line in Coconut source)
    """
    width :: Doc ann -> (Int -> Doc ann) -> Doc ann
    -- doc, followed by func of the width doc took up
    """  #248 (line in Coconut source)
    return _coconut_tail_call(column, lambda start: _cat(doc, column(lambda end: func(end - start))))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(width)  #244 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def fill(n: int, doc: T.Any) -> Doc:  #252 (line in Coconut source)
    """
    fill :: Int -> Doc ann -> Doc ann
    -- doc, padded with spaces to width n
    """  #256 (line in Coconut source)
    return _coconut_tail_call(width, doc, lambda w: spaces(n - w))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill)  #252 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def fillBreak(n: int, doc: T.Any) -> Doc:  #260 (line in Coconut source)
    """
    fillBreak :: Int -> Doc ann -> Doc ann
    -- like fill, but with a line break (to indentation n) when doc is wider
    """  #264 (line in Coconut source)
    return _coconut_tail_call(width, doc, lambda w: nest(n, line_) if w > n else spaces(n - w))  #265 (line in Coconut source)


# Combining docs:




if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillBreak)  #260 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(x, y):  #274 (line in Coconut source)
    """
    (<+>) :: Doc ann -> Doc ann -> Doc ann
    -- x and y with a space between them
    """  #278 (line in Coconut source)
    return _coconut_tail_call(_cat, x, " ", y)  #279 (line in Coconut source)



def concatWith(func: _coconut.typing.Callable[[Doc, Doc], Doc], docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #282 (line in Coconut source)
    """
    concatWith :: Foldable t => (Doc ann -> Doc ann -> Doc ann) -> t (Doc ann) -> Doc ann
    """  #285 (line in Coconut source)
    _coconut_where_ds_0 = _builtins.list(map(_doc, docs))  #287 (line in Coconut source)


    return reduce(func, _coconut_where_ds_0) if _coconut_where_ds_0 else _Empty()  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatWith)  #282 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def hsep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #290 (line in Coconut source)
    """
    hsep :: [Doc ann] -> Doc ann
    -- docs separated by spaces
    """  #294 (line in Coconut source)
    return _coconut_tail_call(concatWith, (_coconut_op_U3c_U2b_U3e), docs)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsep)  #290 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def vsep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #298 (line in Coconut source)
    """
    vsep :: [Doc ann] -> Doc ann
    -- docs separated by lines (spaces when grouped)
    """  #302 (line in Coconut source)
    return _coconut_tail_call(concatWith, _coconut_complex_partial(_cat, {1: line}, 3, ()), docs)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsep)  #298 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def fillSep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #306 (line in Coconut source)
    """
    fillSep :: [Doc ann] -> Doc ann
    -- docs separated by softlines: as many on each line as fit
    """  #310 (line in Coconut source)
    return _coconut_tail_call(concatWith, _coconut_complex_partial(_cat, {1: softline}, 3, ()), docs)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillSep)  #306 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def sep(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #314 (line in Coconut source)
    """
    sep :: [Doc ann] -> Doc ann
    -- hsep if it fits, else vsep
    """  #318 (line in Coconut source)
    return _coconut_tail_call((group), vsep(docs))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sep)  #314 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def hcat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #322 (line in Coconut source)
    """
    hcat :: [Doc ann] -> Doc ann
    """  #325 (line in Coconut source)
    return _coconut_tail_call(concatWith, _Cat, docs)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcat)  #322 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def vcat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #329 (line in Coconut source)
    """
    vcat :: [Doc ann] -> Doc ann
    -- docs separated by line's (nothing when grouped)
    """  #333 (line in Coconut source)
    return _coconut_tail_call(concatWith, _coconut_complex_partial(_cat, {1: line_}, 3, ()), docs)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcat)  #329 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def fillCat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #337 (line in Coconut source)
    """
    fillCat :: [Doc ann] -> Doc ann
    """  #340 (line in Coconut source)
    return _coconut_tail_call(concatWith, _coconut_complex_partial(_cat, {1: softline_}, 3, ()), docs)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillCat)  #337 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def cat(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #344 (line in Coconut source)
    """
    cat :: [Doc ann] -> Doc ann
    -- hcat if it fits, else vcat
    """  #348 (line in Coconut source)
    return _coconut_tail_call((group), vcat(docs))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cat)  #344 (line in Coconut source)


def punctuate(p: T.Any, docs: _coconut.typing.Iterable[T.Any]) -> T.List[Doc]:  #352 (line in Coconut source)
    """
    punctuate :: Doc ann -> [Doc ann] -> [Doc ann]
    -- p appended to every doc but the last
    """  #356 (line in Coconut source)
    _coconut_where_ds_1 = _builtins.list(map(_doc, docs))  #358 (line in Coconut source)


    return [_cat(d, p) if i < len(_coconut_where_ds_1) - 1 else d for i, d in enumerate(_coconut_where_ds_1)]  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(punctuate)  #352 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def enclose(l: T.Any, r: T.Any, doc: T.Any) -> Doc:  #361 (line in Coconut source)
    """
    enclose :: Doc ann -> Doc ann -> Doc ann -> Doc ann
    """  #364 (line in Coconut source)
    return _coconut_tail_call(_cat, l, doc, r)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enclose)  #361 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def surround(doc: T.Any, l: T.Any, r: T.Any) -> Doc:  #368 (line in Coconut source)
    """
    surround :: Doc ann -> Doc ann -> Doc ann -> Doc ann
    """  #371 (line in Coconut source)
    return _coconut_tail_call(_cat, l, doc, r)  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(surround)  #368 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def encloseSep(l: T.Any, r: T.Any, s: T.Any, docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #375 (line in Coconut source)
    """
    encloseSep :: Doc ann -> Doc ann -> Doc ann -> [Doc ann] -> Doc ann
    -- docs between l and r, with s before every doc but the first:
    --  "[1, 2, 3]" on one line, or with the separators lined up
    """  #380 (line in Coconut source)
    ds = _builtins.list(docs)  #381 (line in Coconut source)
    if len(ds) <= 1:  #382 (line in Coconut source)
        return _coconut_tail_call(_cat, l, hcat(ds), r)  #383 (line in Coconut source)
    return _coconut_tail_call(_cat, cat((_cat(sep_, d) for sep_, d in zip((l,) + (s,) * (len(ds) - 1), ds))), r)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encloseSep)  #375 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def list(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #387 (line in Coconut source)
    """
    list :: [Doc ann] -> Doc ann
    -- [a, b, c] on one line, or one item per line with leading commas
    """  #391 (line in Coconut source)
    return _coconut_tail_call((group), encloseSep(flatAlt("[ ", "["), flatAlt(" ]", "]"), ", ", docs))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list)  #387 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def tupled(docs: _coconut.typing.Iterable[T.Any]) -> Doc:  #395 (line in Coconut source)
    """
    tupled :: [Doc ann] -> Doc ann
    -- (a, b, c) on one line, or one item per line with leading commas
    """  #399 (line in Coconut source)
    return _coconut_tail_call((group), encloseSep(flatAlt("( ", "("), flatAlt(" )", ")"), ", ", docs))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tupled)  #395 (line in Coconut source)


def plural(one: T.Any, many: T.Any, n: int) -> T.Any:  #403 (line in Coconut source)
    """
    plural :: (Num amount, Eq amount) => doc -> doc -> amount -> doc
    """  #406 (line in Coconut source)
    return one if n == 1 else many  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plural)  #403 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def squotes(doc: T.Any) -> Doc:  #410 (line in Coconut source)
    return _coconut_tail_call(enclose, "'", "'", doc)  #410 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(squotes)  #410 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def dquotes(doc: T.Any) -> Doc:  #411 (line in Coconut source)
    return _coconut_tail_call(enclose, '"', '"', doc)  #411 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dquotes)  #411 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def parens(doc: T.Any) -> Doc:  #412 (line in Coconut source)
    return _coconut_tail_call(enclose, "(", ")", doc)  #412 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parens)  #412 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def angles(doc: T.Any) -> Doc:  #413 (line in Coconut source)
    return _coconut_tail_call(enclose, "<", ">", doc)  #413 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(angles)  #413 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def brackets(doc: T.Any) -> Doc:  #414 (line in Coconut source)
    return _coconut_tail_call(enclose, "[", "]", doc)  #414 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(brackets)  #414 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def braces(doc: T.Any) -> Doc:  #415 (line in Coconut source)
    return _coconut_tail_call(enclose, "{", "}", doc)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(braces)  #415 (line in Coconut source)


lparen, rparen, langle, rangle, lbracket, rbracket, lbrace, rbrace = map(_Text, "()<>[]{}")  #418 (line in Coconut source)
squote, dquote, semi, colon, comma, space, dot, slash, backslash, equals, pipe = map(_Text, "'\";:, ./\\=|")  #419 (line in Coconut source)


# Annotations:


@_coconut_tco  #425 (line in Coconut source)
def annotate(ann: T.Any, doc: T.Any) -> Doc:  #425 (line in Coconut source)
    """
    annotate :: ann -> Doc ann -> Doc ann
    """  #428 (line in Coconut source)
    return _coconut_tail_call(_Annotated, ann, _doc(doc))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotate)  #425 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def alterAnnotations(func: _coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]], doc: T.Any) -> Doc:  #432 (line in Coconut source)
    """
    alterAnnotations :: (ann -> [ann']) -> Doc ann -> Doc ann'
    """  #435 (line in Coconut source)
    return _coconut_tail_call(_Alter, func, _doc(doc))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterAnnotations)  #432 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def unAnnotate(doc: T.Any) -> Doc:  #439 (line in Coconut source)
    """
    unAnnotate :: Doc ann -> Doc xxx
    """  #442 (line in Coconut source)
    return _coconut_tail_call(alterAnnotations, const(()), doc)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unAnnotate)  #439 (line in Coconut source)


@_coconut_tco  #446 (line in Coconut source)
def reAnnotate(func: _coconut.typing.Callable[[T.Any], T.Any], doc: T.Any) -> Doc:  #446 (line in Coconut source)
    """
    reAnnotate :: (ann -> ann') -> Doc ann -> Doc ann'
    """  #449 (line in Coconut source)
    return _coconut_tail_call(alterAnnotations, lambda a: (func(a),), doc)  #450 (line in Coconut source)


# Layout:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reAnnotate)  #446 (line in Coconut source)


class _coconut_case_data_PageWidth(_coconut.case_data):  #456 (line in Coconut source)
    """
    data PageWidth = AvailablePerLine Int Double | Unbounded
    """  #459 (line in Coconut source)
    __slots__ = ()  #456 (line in Coconut source)
_coconut_case_data_PageWidth.__name__ = _coconut_case_data_PageWidth.__qualname__ = _coconut_py_str('PageWidth')  #456 (line in Coconut source)
class AvailablePerLine(_coconut_case_data_PageWidth, _coconut.typing.NamedTuple("AvailablePerLine", [("lineLength", 'int'), ("ribbonFraction", 'float')]), _coconut.case_data_variant):  #460 (line in Coconut source)
    __slots__ = ()  #460 (line in Coconut source)
    _coconut_is_data = True  #460 (line in Coconut source)
    __match_args__ = ('lineLength', 'ribbonFraction')  #460 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #460 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #460 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #460 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #460 (line in Coconut source)
    def __eq__(self, other):  #460 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #460 (line in Coconut source)
    def __hash__(self):  #460 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #460 (line in Coconut source)
    if not TYPE_CHECKING:  #460 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #460 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #460 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #460 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #460 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lineLength, ribbonFraction,) = _coconut.data_field_getters(2)  #460 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #460 (line in Coconut source)

class Unbounded(_coconut_case_data_PageWidth, _coconut.collections.namedtuple("Unbounded", ()), _coconut.case_data_variant):  #461 (line in Coconut source)
    __slots__ = ()  #461 (line in Coconut source)
    _coconut_is_data = True  #461 (line in Coconut source)
    __match_args__ = ()  #461 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #461 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #461 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #461 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #461 (line in Coconut source)
    def __eq__(self, other):  #461 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #461 (line in Coconut source)
    def __hash__(self):  #461 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #461 (line in Coconut source)
    if not TYPE_CHECKING:  #461 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #461 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #461 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #461 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #461 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #461 (line in Coconut source)



if TYPE_CHECKING:  #456 (line in Coconut source)
    PageWidth = AvailablePerLine | Unbounded  #456 (line in Coconut source)
else:  #456 (line in Coconut source)
    PageWidth = _coconut_case_data_PageWidth  #456 (line in Coconut source)

class LayoutOptions(_coconut.typing.NamedTuple("LayoutOptions", [("layoutPageWidth", 'PageWidth')])):  #464 (line in Coconut source)
    __slots__ = ()  #464 (line in Coconut source)
    _coconut_is_data = True  #464 (line in Coconut source)
    __match_args__ = ('layoutPageWidth',)  #464 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #464 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #464 (line in Coconut source)
    def __eq__(self, other):  #464 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #464 (line in Coconut source)
    def __hash__(self):  #464 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #464 (line in Coconut source)
    if not TYPE_CHECKING:  #464 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #464 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #464 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #464 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #464 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (layoutPageWidth,) = _coconut.data_field_getters(1)  #464 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #464 (line in Coconut source)


#: defaultLayoutOptions :: LayoutOptions
#: -- 80 columns
defaultLayoutOptions: LayoutOptions = LayoutOptions(AvailablePerLine(80, 1.0))  #468 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #468 (line in Coconut source)


class _coconut_case_data_SimpleDoc(_coconut.case_data):  #471 (line in Coconut source)
    """
    the elements of a SimpleDocStream, which here is a tuple of them
    """  #474 (line in Coconut source)
    __slots__ = ()  #471 (line in Coconut source)
_coconut_case_data_SimpleDoc.__name__ = _coconut_case_data_SimpleDoc.__qualname__ = _coconut_py_str('SimpleDoc')  #471 (line in Coconut source)
class SText(_coconut_case_data_SimpleDoc, _coconut.typing.NamedTuple("SText", [("text", 'str')]), _coconut.case_data_variant):  #475 (line in Coconut source)
    __slots__ = ()  #475 (line in Coconut source)
    _coconut_is_data = True  #475 (line in Coconut source)
    __match_args__ = ('text',)  #475 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #475 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #475 (line in Coconut source)
    def __eq__(self, other):  #475 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #475 (line in Coconut source)
    def __hash__(self):  #475 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #475 (line in Coconut source)
    if not TYPE_CHECKING:  #475 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #475 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #475 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #475 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #475 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #475 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #475 (line in Coconut source)

class SLine(_coconut_case_data_SimpleDoc, _coconut.typing.NamedTuple("SLine", [("indent", 'int')]), _coconut.case_data_variant):  #476 (line in Coconut source)
    __slots__ = ()  #476 (line in Coconut source)
    _coconut_is_data = True  #476 (line in Coconut source)
    __match_args__ = ('indent',)  #476 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #476 (line in Coconut source)
    def __eq__(self, other):  #476 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #476 (line in Coconut source)
    def __hash__(self):  #476 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #476 (line in Coconut source)
    if not TYPE_CHECKING:  #476 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #476 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #476 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #476 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #476 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent,) = _coconut.data_field_getters(1)  #476 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #476 (line in Coconut source)

class SAnnPush(_coconut_case_data_SimpleDoc, _coconut.typing.NamedTuple("SAnnPush", [("ann", 'T.Any')]), _coconut.case_data_variant):  #477 (line in Coconut source)
    __slots__ = ()  #477 (line in Coconut source)
    _coconut_is_data = True  #477 (line in Coconut source)
    __match_args__ = ('ann',)  #477 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #477 (line in Coconut source)
    def __eq__(self, other):  #477 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #477 (line in Coconut source)
    def __hash__(self):  #477 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #477 (line in Coconut source)
    if not TYPE_CHECKING:  #477 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #477 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #477 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #477 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #477 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ann,) = _coconut.data_field_getters(1)  #477 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #477 (line in Coconut source)

class SAnnPop(_coconut_case_data_SimpleDoc, _coconut.collections.namedtuple("SAnnPop", ()), _coconut.case_data_variant):  #478 (line in Coconut source)
    __slots__ = ()  #478 (line in Coconut source)
    _coconut_is_data = True  #478 (line in Coconut source)
    __match_args__ = ()  #478 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #478 (line in Coconut source)
    def __eq__(self, other):  #478 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #478 (line in Coconut source)
    def __hash__(self):  #478 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #478 (line in Coconut source)
    if not TYPE_CHECKING:  #478 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #478 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #478 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #478 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #478 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #478 (line in Coconut source)



if TYPE_CHECKING:  #471 (line in Coconut source)
    SimpleDoc = SText | SLine | SAnnPush | SAnnPop  #471 (line in Coconut source)
else:  #471 (line in Coconut source)
    SimpleDoc = _coconut_case_data_SimpleDoc  #471 (line in Coconut source)

if TYPE_CHECKING:  #481 (line in Coconut source)
    SimpleDocStream: _coconut.typing.TypeAlias = 'T.Tuple[SimpleDoc, ...]'  #481 (line in Coconut source)
else:  #481 (line in Coconut source)
    SimpleDocStream = _coconut_type_alias('SimpleDocStream', 'T.Tuple[SimpleDoc, ...]', _coconut.globals())  #481 (line in Coconut source)



# The engine's stack is a linked list (item, rest) of these:
class _Item(_coconut.typing.NamedTuple("_Item", [("indent", 'int'), ("flat", 'bool'), ("alter", '_coconut.typing.Callable[[T.Any], _coconut.typing.Sequence[T.Any]]'), ("doc", 'Doc')])):  #485 (line in Coconut source)
    __slots__ = ()  #485 (line in Coconut source)
    _coconut_is_data = True  #485 (line in Coconut source)
    __match_args__ = ('indent', 'flat', 'alter', 'doc')  #485 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #485 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #485 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #485 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #485 (line in Coconut source)
    def __eq__(self, other):  #485 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #485 (line in Coconut source)
    def __hash__(self):  #485 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #485 (line in Coconut source)
    if not TYPE_CHECKING:  #485 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #485 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #485 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #485 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #485 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (indent, flat, alter, doc,) = _coconut.data_field_getters(4)  #485 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #485 (line in Coconut source)

class _Undo(_coconut.typing.NamedTuple("_Undo", [("count", 'int')])):  #486 (line in Coconut source)
    __slots__ = ()  #486 (line in Coconut source)
    _coconut_is_data = True  #486 (line in Coconut source)
    __match_args__ = ('count',)  #486 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #486 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #486 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #486 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #486 (line in Coconut source)
    def __eq__(self, other):  #486 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #486 (line in Coconut source)
    def __hash__(self):  #486 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #486 (line in Coconut source)
    if not TYPE_CHECKING:  #486 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #486 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #486 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #486 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #486 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (count,) = _coconut.data_field_getters(1)  #486 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #486 (line in Coconut source)



def _single(ann: T.Any) -> _coconut.typing.Sequence[T.Any]:  #489 (line in Coconut source)
    return (ann,)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #489 (line in Coconut source)


def _limit(page: _coconut.typing.Optional[PageWidth], nl: int) -> float:  #492 (line in Coconut source)
    """The last column the current line may reach."""  #493 (line in Coconut source)
    _coconut_case_match_to_1 = page  #494 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #495 (line in Coconut source)
    if TYPE_CHECKING:  #495 (line in Coconut source)
        w = _coconut_sentinel  #495 (line in Coconut source)
        r = _coconut_sentinel  #495 (line in Coconut source)
    _coconut_match_temp_20 = AvailablePerLine  #495 (line in Coconut source)
    _coconut_match_temp_21 = _coconut.getattr(_coconut_match_temp_20, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_20)  #495 (line in Coconut source)
    _coconut_case_match_check_1 = True  #495 (line in Coconut source)
    if _coconut_case_match_check_1:  #495 (line in Coconut source)
        _coconut_case_match_check_1 = False  #495 (line in Coconut source)
        if not _coconut_case_match_check_1:  #495 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #495 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #495 (line in Coconut source)
            if (_coconut_match_temp_21) and (_coconut.isinstance(_coconut_case_match_to_1, AvailablePerLine)):  #495 (line in Coconut source)
                if TYPE_CHECKING:  #495 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_case_match_to_1  #495 (line in Coconut source)
                else:  #495 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_tuple_getitem(_coconut_case_match_to_1, _coconut_all_fields)  #495 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_22) >= 2:  #495 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_match_temp_22[0]  #495 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_22[1]  #495 (line in Coconut source)
                    _coconut_match_temp_23 = (_coconut.len(_coconut_match_temp_22) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_22) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_match_temp_22[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_match_temp_22) == 2  #495 (line in Coconut source)
                    if _coconut_match_temp_23:  #495 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #495 (line in Coconut source)
            if _coconut_case_match_check_1:  #495 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #495 (line in Coconut source)
                    w = _coconut_match_set_name_w  #495 (line in Coconut source)
                if _coconut_match_set_name_r is not _coconut_sentinel:  #495 (line in Coconut source)
                    r = _coconut_match_set_name_r  #495 (line in Coconut source)

        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #495 (line in Coconut source)
            if (not _coconut_match_temp_21) and (_coconut.isinstance(_coconut_case_match_to_1, AvailablePerLine)):  #495 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_self_match(AvailablePerLine, _coconut_case_match_to_1)  # type: _coconut.bool  #495 (line in Coconut source)
                _coconut_case_match_check_1 = True  #495 (line in Coconut source)
            if _coconut_case_match_check_1:  #495 (line in Coconut source)
                _coconut_case_match_check_1 = False  #495 (line in Coconut source)
                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #495 (line in Coconut source)
                    if _coconut_match_temp_24:  #495 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'AvailablePerLine' only supports 1)")  #495 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #495 (line in Coconut source)

                if not _coconut_case_match_check_1:  #495 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #495 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #495 (line in Coconut source)
                    if not _coconut_match_temp_24:  #495 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut.getattr(AvailablePerLine, '__match_args__', ())  # type: _coconut.typing.Any  #495 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_25, _coconut.tuple):  #495 (line in Coconut source)
                            raise _coconut.TypeError("AvailablePerLine.__match_args__ must be a tuple")  #495 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_25) < 2:  #495 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'AvailablePerLine' only supports %s)" % (_coconut.len(_coconut_match_temp_25),))  #495 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_25[0], _coconut_sentinel)  #495 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_25[1], _coconut_sentinel)  #495 (line in Coconut source)
                        if (_coconut_match_temp_26 is not _coconut_sentinel) and (_coconut_match_temp_27 is not _coconut_sentinel):  #495 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_26  #495 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_27  #495 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #495 (line in Coconut source)
                    if _coconut_case_match_check_1:  #495 (line in Coconut source)
                        if _coconut_match_set_name_w is not _coconut_sentinel:  #495 (line in Coconut source)
                            w = _coconut_match_set_name_w  #495 (line in Coconut source)
                        if _coconut_match_set_name_r is not _coconut_sentinel:  #495 (line in Coconut source)
                            r = _coconut_match_set_name_r  #495 (line in Coconut source)




    if _coconut_case_match_check_1 is True:  #495 (line in Coconut source)
        return min(w, nl + max(0, min(w, _math.floor(w * r))))  #496 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #497 (line in Coconut source)
        return _math.inf  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #492 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def _layout(page: _coconut.typing.Optional[PageWidth], doc: Doc) -> SimpleDocStream:  #501 (line in Coconut source)
# page is None for layoutCompact
    return _coconut_tail_call((_fix_trailing), _best(page, 0, 0, (_Item(0, False, _single, doc), ()), ()))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layout)  #501 (line in Coconut source)


@_coconut_tco  #506 (line in Coconut source)
def _best(page: _coconut.typing.Optional[PageWidth], nl: int, cc: int, stack: T.Any, out: T.Any) -> T.Any:  #506 (line in Coconut source)
    """Lay out the items on stack, consing the elements onto out (reversed)."""  #507 (line in Coconut source)
    while True:  #506 (line in Coconut source)
        if not stack:  #508 (line in Coconut source)
            return out  #509 (line in Coconut source)
        top, rest = stack  #510 (line in Coconut source)
        if (isinstance)(top, _Undo):  #511 (line in Coconut source)
            try:  #512 (line in Coconut source)
                _coconut_tre_check_0 = _best is _coconut_recursive_func_1  #512 (line in Coconut source)
            except _coconut.NameError:  #512 (line in Coconut source)
                _coconut_tre_check_0 = False  #512 (line in Coconut source)
            if _coconut_tre_check_0:  #512 (line in Coconut source)
                (page, nl, cc, stack, out,) = (page, nl, cc, rest, _cons_n(SAnnPop(), top.count, out),)  #512 (line in Coconut source)
                continue  #512 (line in Coconut source)
            else:  #512 (line in Coconut source)
                return _coconut_tail_call(_best, page, nl, cc, rest, _cons_n(SAnnPop(), top.count, out))  #512 (line in Coconut source)

        return _coconut_tail_call(_best_item, page, nl, cc, top, rest, out)  #513 (line in Coconut source)
        return None  #506 (line in Coconut source)


_coconut_recursive_func_1 = _best  #506 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best)  #506 (line in Coconut source)


@_coconut_tco  #516 (line in Coconut source)
def _cons_n(x: T.Any, n: int, out: T.Any) -> T.Any:  #516 (line in Coconut source)
    while True:  #516 (line in Coconut source)
        if n == 0:  #516 (line in Coconut source)
            return out  #516 (line in Coconut source)
        try:  #516 (line in Coconut source)
            _coconut_tre_check_0 = _cons_n is _coconut_recursive_func_2  #516 (line in Coconut source)
        except _coconut.NameError:  #516 (line in Coconut source)
            _coconut_tre_check_0 = False  #516 (line in Coconut source)
        if _coconut_tre_check_0:  #516 (line in Coconut source)
            (x, n, out,) = (x, n - 1, (x, out),)  #516 (line in Coconut source)
            continue  #516 (line in Coconut source)
        else:  #516 (line in Coconut source)
            return _coconut_tail_call(_cons_n, x, n - 1, (x, out))  #516 (line in Coconut source)
        return None  #516 (line in Coconut source)


_coconut_recursive_func_2 = _cons_n  #516 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_n)  #516 (line in Coconut source)


def _push(item: _Item, doc: T.Any, rest: T.Any) -> T.Any:  #519 (line in Coconut source)
    return (item._replace(doc=doc), rest)  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #519 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def _best_item(page: _coconut.typing.Optional[PageWidth], nl: int, cc: int, item: _Item, rest: T.Any, out: T.Any) -> T.Any:  #522 (line in Coconut source)
    i, flat, alter, doc = item  #523 (line in Coconut source)
    _coconut_case_match_to_2 = doc  #524 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #525 (line in Coconut source)
    _coconut_match_temp_28 = _Empty  #525 (line in Coconut source)
    _coconut_match_temp_29 = _coconut.getattr(_coconut_match_temp_28, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_28, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_28)  #525 (line in Coconut source)
    _coconut_case_match_check_2 = True  #525 (line in Coconut source)
    if _coconut_case_match_check_2:  #525 (line in Coconut source)
        _coconut_case_match_check_2 = False  #525 (line in Coconut source)
        if not _coconut_case_match_check_2:  #525 (line in Coconut source)
            if (_coconut_match_temp_29) and (_coconut.isinstance(_coconut_case_match_to_2, _Empty)):  #525 (line in Coconut source)
                _coconut_match_temp_30 = (_coconut_tuple_len(_coconut_case_match_to_2) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_2, i) == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_2) == 0  #525 (line in Coconut source)
                if _coconut_match_temp_30:  #525 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #525 (line in Coconut source)

        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #525 (line in Coconut source)
            if (not _coconut_match_temp_29) and (_coconut.isinstance(_coconut_case_match_to_2, _Empty)):  #525 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_self_match(_Empty, _coconut_case_match_to_2)  # type: _coconut.bool  #525 (line in Coconut source)
                _coconut_case_match_check_2 = True  #525 (line in Coconut source)
            if _coconut_case_match_check_2:  #525 (line in Coconut source)
                _coconut_case_match_check_2 = False  #525 (line in Coconut source)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #525 (line in Coconut source)
                    if _coconut_match_temp_31:  #525 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #525 (line in Coconut source)

                if not _coconut_case_match_check_2:  #525 (line in Coconut source)
                    if not _coconut_match_temp_31:  #525 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut.getattr(_Empty, '__match_args__', ())  # type: _coconut.typing.Any  #525 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_32, _coconut.tuple):  #525 (line in Coconut source)
                            raise _coconut.TypeError("_Empty.__match_args__ must be a tuple")  #525 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_32) < 0:  #525 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_Empty' only supports %s)" % (_coconut.len(_coconut_match_temp_32),))  #525 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #525 (line in Coconut source)




    if _coconut_case_match_check_2 is True:  #525 (line in Coconut source)
        return _coconut_tail_call(_best, page, nl, cc, rest, out)  #526 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #527 (line in Coconut source)
        if TYPE_CHECKING:  #527 (line in Coconut source)
            t = _coconut_sentinel  #527 (line in Coconut source)
        _coconut_match_temp_33 = _Text  #527 (line in Coconut source)
        _coconut_match_temp_34 = _coconut.getattr(_coconut_match_temp_33, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_33)  #527 (line in Coconut source)
        _coconut_case_match_check_2 = True  #527 (line in Coconut source)
        if _coconut_case_match_check_2:  #527 (line in Coconut source)
            _coconut_case_match_check_2 = False  #527 (line in Coconut source)
            if not _coconut_case_match_check_2:  #527 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #527 (line in Coconut source)
                if (_coconut_match_temp_34) and (_coconut.isinstance(_coconut_case_match_to_2, _Text)):  #527 (line in Coconut source)
                    if TYPE_CHECKING:  #527 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_case_match_to_2  #527 (line in Coconut source)
                    else:  #527 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #527 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_35) >= 1:  #527 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_35[0]  #527 (line in Coconut source)
                        _coconut_match_temp_36 = (_coconut.len(_coconut_match_temp_35) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_35) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_35[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_35) == 1  #527 (line in Coconut source)
                        if _coconut_match_temp_36:  #527 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #527 (line in Coconut source)
                if _coconut_case_match_check_2:  #527 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #527 (line in Coconut source)
                        t = _coconut_match_set_name_t  #527 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #527 (line in Coconut source)
                if (not _coconut_match_temp_34) and (_coconut.isinstance(_coconut_case_match_to_2, _Text)):  #527 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_self_match(_Text, _coconut_case_match_to_2)  # type: _coconut.bool  #527 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #527 (line in Coconut source)
                if _coconut_case_match_check_2:  #527 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #527 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #527 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_sentinel  #527 (line in Coconut source)
                        if _coconut_match_temp_37:  #527 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_case_match_to_2  #527 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #527 (line in Coconut source)
                        if _coconut_case_match_check_2:  #527 (line in Coconut source)
                            if _coconut_match_set_name_t is not _coconut_sentinel:  #527 (line in Coconut source)
                                t = _coconut_match_set_name_t  #527 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #527 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_sentinel  #527 (line in Coconut source)
                        if not _coconut_match_temp_37:  #527 (line in Coconut source)
                            _coconut_match_temp_38 = _coconut.getattr(_Text, '__match_args__', ())  # type: _coconut.typing.Any  #527 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_38, _coconut.tuple):  #527 (line in Coconut source)
                                raise _coconut.TypeError("_Text.__match_args__ must be a tuple")  #527 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_38) < 1:  #527 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Text' only supports %s)" % (_coconut.len(_coconut_match_temp_38),))  #527 (line in Coconut source)
                            _coconut_match_temp_39 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_38[0], _coconut_sentinel)  #527 (line in Coconut source)
                            if _coconut_match_temp_39 is not _coconut_sentinel:  #527 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_39  #527 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #527 (line in Coconut source)
                        if _coconut_case_match_check_2:  #527 (line in Coconut source)
                            if _coconut_match_set_name_t is not _coconut_sentinel:  #527 (line in Coconut source)
                                t = _coconut_match_set_name_t  #527 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #527 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc + len(t), rest, (SText(t), out))  #528 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #529 (line in Coconut source)
        _coconut_match_temp_40 = _Line  #529 (line in Coconut source)
        _coconut_match_temp_41 = _coconut.getattr(_coconut_match_temp_40, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_40)  #529 (line in Coconut source)
        _coconut_case_match_check_2 = True  #529 (line in Coconut source)
        if _coconut_case_match_check_2:  #529 (line in Coconut source)
            _coconut_case_match_check_2 = False  #529 (line in Coconut source)
            if not _coconut_case_match_check_2:  #529 (line in Coconut source)
                if (_coconut_match_temp_41) and (_coconut.isinstance(_coconut_case_match_to_2, _Line)):  #529 (line in Coconut source)
                    _coconut_match_temp_42 = (_coconut_tuple_len(_coconut_case_match_to_2) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_2) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_2, i) == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_2) == 0  #529 (line in Coconut source)
                    if _coconut_match_temp_42:  #529 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #529 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #529 (line in Coconut source)
                if (not _coconut_match_temp_41) and (_coconut.isinstance(_coconut_case_match_to_2, _Line)):  #529 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_self_match(_Line, _coconut_case_match_to_2)  # type: _coconut.bool  #529 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #529 (line in Coconut source)
                if _coconut_case_match_check_2:  #529 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #529 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #529 (line in Coconut source)
                        if _coconut_match_temp_43:  #529 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #529 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #529 (line in Coconut source)
                        if not _coconut_match_temp_43:  #529 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut.getattr(_Line, '__match_args__', ())  # type: _coconut.typing.Any  #529 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_44, _coconut.tuple):  #529 (line in Coconut source)
                                raise _coconut.TypeError("_Line.__match_args__ must be a tuple")  #529 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_44) < 0:  #529 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_Line' only supports %s)" % (_coconut.len(_coconut_match_temp_44),))  #529 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #529 (line in Coconut source)




        if _coconut_case_match_check_2 and not (not flat):  #529 (line in Coconut source)
            _coconut_case_match_check_2 = False  #529 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #529 (line in Coconut source)
            if TYPE_CHECKING:  #529 (line in Coconut source)
                assert not flat  #529 (line in Coconut source)
            return _coconut_tail_call(_best, page, i, i, rest, (SLine(i), out))  #530 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #531 (line in Coconut source)
        if TYPE_CHECKING:  #531 (line in Coconut source)
            default = _coconut_sentinel  #531 (line in Coconut source)
            flat_doc = _coconut_sentinel  #531 (line in Coconut source)
        _coconut_match_temp_45 = _FlatAlt  #531 (line in Coconut source)
        _coconut_match_temp_46 = _coconut.getattr(_coconut_match_temp_45, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_45)  #531 (line in Coconut source)
        _coconut_case_match_check_2 = True  #531 (line in Coconut source)
        if _coconut_case_match_check_2:  #531 (line in Coconut source)
            _coconut_case_match_check_2 = False  #531 (line in Coconut source)
            if not _coconut_case_match_check_2:  #531 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_sentinel  #531 (line in Coconut source)
                _coconut_match_set_name_flat_doc = _coconut_sentinel  #531 (line in Coconut source)
                if (_coconut_match_temp_46) and (_coconut.isinstance(_coconut_case_match_to_2, _FlatAlt)):  #531 (line in Coconut source)
                    if TYPE_CHECKING:  #531 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_case_match_to_2  #531 (line in Coconut source)
                    else:  #531 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #531 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_47) >= 2:  #531 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_47[0]  #531 (line in Coconut source)
                        _coconut_match_set_name_flat_doc = _coconut_match_temp_47[1]  #531 (line in Coconut source)
                        _coconut_match_temp_48 = (_coconut.len(_coconut_match_temp_47) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_47) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_47[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_47) == 2  #531 (line in Coconut source)
                        if _coconut_match_temp_48:  #531 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #531 (line in Coconut source)
                if _coconut_case_match_check_2:  #531 (line in Coconut source)
                    if _coconut_match_set_name_default is not _coconut_sentinel:  #531 (line in Coconut source)
                        default = _coconut_match_set_name_default  #531 (line in Coconut source)
                    if _coconut_match_set_name_flat_doc is not _coconut_sentinel:  #531 (line in Coconut source)
                        flat_doc = _coconut_match_set_name_flat_doc  #531 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #531 (line in Coconut source)
                if (not _coconut_match_temp_46) and (_coconut.isinstance(_coconut_case_match_to_2, _FlatAlt)):  #531 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_self_match(_FlatAlt, _coconut_case_match_to_2)  # type: _coconut.bool  #531 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #531 (line in Coconut source)
                if _coconut_case_match_check_2:  #531 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #531 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #531 (line in Coconut source)
                        if _coconut_match_temp_49:  #531 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FlatAlt' only supports 1)")  #531 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #531 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #531 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_sentinel  #531 (line in Coconut source)
                        _coconut_match_set_name_flat_doc = _coconut_sentinel  #531 (line in Coconut source)
                        if not _coconut_match_temp_49:  #531 (line in Coconut source)
                            _coconut_match_temp_50 = _coconut.getattr(_FlatAlt, '__match_args__', ())  # type: _coconut.typing.Any  #531 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_50, _coconut.tuple):  #531 (line in Coconut source)
                                raise _coconut.TypeError("_FlatAlt.__match_args__ must be a tuple")  #531 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_50) < 2:  #531 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FlatAlt' only supports %s)" % (_coconut.len(_coconut_match_temp_50),))  #531 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_50[0], _coconut_sentinel)  #531 (line in Coconut source)
                            _coconut_match_temp_52 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_50[1], _coconut_sentinel)  #531 (line in Coconut source)
                            if (_coconut_match_temp_51 is not _coconut_sentinel) and (_coconut_match_temp_52 is not _coconut_sentinel):  #531 (line in Coconut source)
                                _coconut_match_set_name_default = _coconut_match_temp_51  #531 (line in Coconut source)
                                _coconut_match_set_name_flat_doc = _coconut_match_temp_52  #531 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #531 (line in Coconut source)
                        if _coconut_case_match_check_2:  #531 (line in Coconut source)
                            if _coconut_match_set_name_default is not _coconut_sentinel:  #531 (line in Coconut source)
                                default = _coconut_match_set_name_default  #531 (line in Coconut source)
                            if _coconut_match_set_name_flat_doc is not _coconut_sentinel:  #531 (line in Coconut source)
                                flat_doc = _coconut_match_set_name_flat_doc  #531 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #531 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc, _push(item, flat_doc if flat else default, rest), out)  #532 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #533 (line in Coconut source)
        if TYPE_CHECKING:  #533 (line in Coconut source)
            left = _coconut_sentinel  #533 (line in Coconut source)
            right = _coconut_sentinel  #533 (line in Coconut source)
        _coconut_match_temp_53 = _Cat  #533 (line in Coconut source)
        _coconut_match_temp_54 = _coconut.getattr(_coconut_match_temp_53, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_53)  #533 (line in Coconut source)
        _coconut_case_match_check_2 = True  #533 (line in Coconut source)
        if _coconut_case_match_check_2:  #533 (line in Coconut source)
            _coconut_case_match_check_2 = False  #533 (line in Coconut source)
            if not _coconut_case_match_check_2:  #533 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #533 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #533 (line in Coconut source)
                if (_coconut_match_temp_54) and (_coconut.isinstance(_coconut_case_match_to_2, _Cat)):  #533 (line in Coconut source)
                    if TYPE_CHECKING:  #533 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_case_match_to_2  #533 (line in Coconut source)
                    else:  #533 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #533 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_55) >= 2:  #533 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_55[0]  #533 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_55[1]  #533 (line in Coconut source)
                        _coconut_match_temp_56 = (_coconut.len(_coconut_match_temp_55) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_55) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_55[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_55) == 2  #533 (line in Coconut source)
                        if _coconut_match_temp_56:  #533 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #533 (line in Coconut source)
                if _coconut_case_match_check_2:  #533 (line in Coconut source)
                    if _coconut_match_set_name_left is not _coconut_sentinel:  #533 (line in Coconut source)
                        left = _coconut_match_set_name_left  #533 (line in Coconut source)
                    if _coconut_match_set_name_right is not _coconut_sentinel:  #533 (line in Coconut source)
                        right = _coconut_match_set_name_right  #533 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #533 (line in Coconut source)
                if (not _coconut_match_temp_54) and (_coconut.isinstance(_coconut_case_match_to_2, _Cat)):  #533 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_self_match(_Cat, _coconut_case_match_to_2)  # type: _coconut.bool  #533 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #533 (line in Coconut source)
                if _coconut_case_match_check_2:  #533 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #533 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #533 (line in Coconut source)
                        if _coconut_match_temp_57:  #533 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Cat' only supports 1)")  #533 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #533 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #533 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #533 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #533 (line in Coconut source)
                        if not _coconut_match_temp_57:  #533 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut.getattr(_Cat, '__match_args__', ())  # type: _coconut.typing.Any  #533 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_58, _coconut.tuple):  #533 (line in Coconut source)
                                raise _coconut.TypeError("_Cat.__match_args__ must be a tuple")  #533 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_58) < 2:  #533 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Cat' only supports %s)" % (_coconut.len(_coconut_match_temp_58),))  #533 (line in Coconut source)
                            _coconut_match_temp_59 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_58[0], _coconut_sentinel)  #533 (line in Coconut source)
                            _coconut_match_temp_60 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_58[1], _coconut_sentinel)  #533 (line in Coconut source)
                            if (_coconut_match_temp_59 is not _coconut_sentinel) and (_coconut_match_temp_60 is not _coconut_sentinel):  #533 (line in Coconut source)
                                _coconut_match_set_name_left = _coconut_match_temp_59  #533 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_60  #533 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #533 (line in Coconut source)
                        if _coconut_case_match_check_2:  #533 (line in Coconut source)
                            if _coconut_match_set_name_left is not _coconut_sentinel:  #533 (line in Coconut source)
                                left = _coconut_match_set_name_left  #533 (line in Coconut source)
                            if _coconut_match_set_name_right is not _coconut_sentinel:  #533 (line in Coconut source)
                                right = _coconut_match_set_name_right  #533 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #533 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc, _push(item, left, _push(item, right, rest)), out)  #534 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #535 (line in Coconut source)
        if TYPE_CHECKING:  #535 (line in Coconut source)
            j = _coconut_sentinel  #535 (line in Coconut source)
            nested = _coconut_sentinel  #535 (line in Coconut source)
        _coconut_match_temp_61 = _Nest  #535 (line in Coconut source)
        _coconut_match_temp_62 = _coconut.getattr(_coconut_match_temp_61, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_61)  #535 (line in Coconut source)
        _coconut_case_match_check_2 = True  #535 (line in Coconut source)
        if _coconut_case_match_check_2:  #535 (line in Coconut source)
            _coconut_case_match_check_2 = False  #535 (line in Coconut source)
            if not _coconut_case_match_check_2:  #535 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_sentinel  #535 (line in Coconut source)
                _coconut_match_set_name_nested = _coconut_sentinel  #535 (line in Coconut source)
                if (_coconut_match_temp_62) and (_coconut.isinstance(_coconut_case_match_to_2, _Nest)):  #535 (line in Coconut source)
                    if TYPE_CHECKING:  #535 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_case_match_to_2  #535 (line in Coconut source)
                    else:  #535 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #535 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_63) >= 2:  #535 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_63[0]  #535 (line in Coconut source)
                        _coconut_match_set_name_nested = _coconut_match_temp_63[1]  #535 (line in Coconut source)
                        _coconut_match_temp_64 = (_coconut.len(_coconut_match_temp_63) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_63) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_63[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_63) == 2  #535 (line in Coconut source)
                        if _coconut_match_temp_64:  #535 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #535 (line in Coconut source)
                if _coconut_case_match_check_2:  #535 (line in Coconut source)
                    if _coconut_match_set_name_j is not _coconut_sentinel:  #535 (line in Coconut source)
                        j = _coconut_match_set_name_j  #535 (line in Coconut source)
                    if _coconut_match_set_name_nested is not _coconut_sentinel:  #535 (line in Coconut source)
                        nested = _coconut_match_set_name_nested  #535 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #535 (line in Coconut source)
                if (not _coconut_match_temp_62) and (_coconut.isinstance(_coconut_case_match_to_2, _Nest)):  #535 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_self_match(_Nest, _coconut_case_match_to_2)  # type: _coconut.bool  #535 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #535 (line in Coconut source)
                if _coconut_case_match_check_2:  #535 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #535 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #535 (line in Coconut source)
                        if _coconut_match_temp_65:  #535 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports 1)")  #535 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #535 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #535 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_sentinel  #535 (line in Coconut source)
                        _coconut_match_set_name_nested = _coconut_sentinel  #535 (line in Coconut source)
                        if not _coconut_match_temp_65:  #535 (line in Coconut source)
                            _coconut_match_temp_66 = _coconut.getattr(_Nest, '__match_args__', ())  # type: _coconut.typing.Any  #535 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_66, _coconut.tuple):  #535 (line in Coconut source)
                                raise _coconut.TypeError("_Nest.__match_args__ must be a tuple")  #535 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_66) < 2:  #535 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports %s)" % (_coconut.len(_coconut_match_temp_66),))  #535 (line in Coconut source)
                            _coconut_match_temp_67 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_66[0], _coconut_sentinel)  #535 (line in Coconut source)
                            _coconut_match_temp_68 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_66[1], _coconut_sentinel)  #535 (line in Coconut source)
                            if (_coconut_match_temp_67 is not _coconut_sentinel) and (_coconut_match_temp_68 is not _coconut_sentinel):  #535 (line in Coconut source)
                                _coconut_match_set_name_j = _coconut_match_temp_67  #535 (line in Coconut source)
                                _coconut_match_set_name_nested = _coconut_match_temp_68  #535 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #535 (line in Coconut source)
                        if _coconut_case_match_check_2:  #535 (line in Coconut source)
                            if _coconut_match_set_name_j is not _coconut_sentinel:  #535 (line in Coconut source)
                                j = _coconut_match_set_name_j  #535 (line in Coconut source)
                            if _coconut_match_set_name_nested is not _coconut_sentinel:  #535 (line in Coconut source)
                                nested = _coconut_match_set_name_nested  #535 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #535 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc, (_Item(i if page is None else i + j, flat, alter, nested), rest), out)  #536 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #537 (line in Coconut source)
        if TYPE_CHECKING:  #537 (line in Coconut source)
            x = _coconut_sentinel  #537 (line in Coconut source)
            y = _coconut_sentinel  #537 (line in Coconut source)
        _coconut_match_temp_69 = _Union  #537 (line in Coconut source)
        _coconut_match_temp_70 = _coconut.getattr(_coconut_match_temp_69, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_69)  #537 (line in Coconut source)
        _coconut_case_match_check_2 = True  #537 (line in Coconut source)
        if _coconut_case_match_check_2:  #537 (line in Coconut source)
            _coconut_case_match_check_2 = False  #537 (line in Coconut source)
            if not _coconut_case_match_check_2:  #537 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #537 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #537 (line in Coconut source)
                if (_coconut_match_temp_70) and (_coconut.isinstance(_coconut_case_match_to_2, _Union)):  #537 (line in Coconut source)
                    if TYPE_CHECKING:  #537 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_case_match_to_2  #537 (line in Coconut source)
                    else:  #537 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #537 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_71) >= 2:  #537 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_71[0]  #537 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_71[1]  #537 (line in Coconut source)
                        _coconut_match_temp_72 = (_coconut.len(_coconut_match_temp_71) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_71) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_71[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_71) == 2  #537 (line in Coconut source)
                        if _coconut_match_temp_72:  #537 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #537 (line in Coconut source)
                if _coconut_case_match_check_2:  #537 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #537 (line in Coconut source)
                        x = _coconut_match_set_name_x  #537 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #537 (line in Coconut source)
                        y = _coconut_match_set_name_y  #537 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #537 (line in Coconut source)
                if (not _coconut_match_temp_70) and (_coconut.isinstance(_coconut_case_match_to_2, _Union)):  #537 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_self_match(_Union, _coconut_case_match_to_2)  # type: _coconut.bool  #537 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #537 (line in Coconut source)
                if _coconut_case_match_check_2:  #537 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #537 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #537 (line in Coconut source)
                        if _coconut_match_temp_73:  #537 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Union' only supports 1)")  #537 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #537 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #537 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #537 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #537 (line in Coconut source)
                        if not _coconut_match_temp_73:  #537 (line in Coconut source)
                            _coconut_match_temp_74 = _coconut.getattr(_Union, '__match_args__', ())  # type: _coconut.typing.Any  #537 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_74, _coconut.tuple):  #537 (line in Coconut source)
                                raise _coconut.TypeError("_Union.__match_args__ must be a tuple")  #537 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_74) < 2:  #537 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Union' only supports %s)" % (_coconut.len(_coconut_match_temp_74),))  #537 (line in Coconut source)
                            _coconut_match_temp_75 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_74[0], _coconut_sentinel)  #537 (line in Coconut source)
                            _coconut_match_temp_76 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_74[1], _coconut_sentinel)  #537 (line in Coconut source)
                            if (_coconut_match_temp_75 is not _coconut_sentinel) and (_coconut_match_temp_76 is not _coconut_sentinel):  #537 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_75  #537 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_76  #537 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #537 (line in Coconut source)
                        if _coconut_case_match_check_2:  #537 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #537 (line in Coconut source)
                                x = _coconut_match_set_name_x  #537 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #537 (line in Coconut source)
                                y = _coconut_match_set_name_y  #537 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #537 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc, _push(item, x, rest) if flat else _choose(page, nl, cc, item, x, y, rest), out)  #538 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #539 (line in Coconut source)
        if TYPE_CHECKING:  #539 (line in Coconut source)
            at_column = _coconut_sentinel  #539 (line in Coconut source)
        _coconut_match_temp_77 = _Column  #539 (line in Coconut source)
        _coconut_match_temp_78 = _coconut.getattr(_coconut_match_temp_77, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_77, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_77)  #539 (line in Coconut source)
        _coconut_case_match_check_2 = True  #539 (line in Coconut source)
        if _coconut_case_match_check_2:  #539 (line in Coconut source)
            _coconut_case_match_check_2 = False  #539 (line in Coconut source)
            if not _coconut_case_match_check_2:  #539 (line in Coconut source)
                _coconut_match_set_name_at_column = _coconut_sentinel  #539 (line in Coconut source)
                if (_coconut_match_temp_78) and (_coconut.isinstance(_coconut_case_match_to_2, _Column)):  #539 (line in Coconut source)
                    if TYPE_CHECKING:  #539 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_case_match_to_2  #539 (line in Coconut source)
                    else:  #539 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #539 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_79) >= 1:  #539 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_match_temp_79[0]  #539 (line in Coconut source)
                        _coconut_match_temp_80 = (_coconut.len(_coconut_match_temp_79) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_79) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_79[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_79) == 1  #539 (line in Coconut source)
                        if _coconut_match_temp_80:  #539 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #539 (line in Coconut source)
                if _coconut_case_match_check_2:  #539 (line in Coconut source)
                    if _coconut_match_set_name_at_column is not _coconut_sentinel:  #539 (line in Coconut source)
                        at_column = _coconut_match_set_name_at_column  #539 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #539 (line in Coconut source)
                if (not _coconut_match_temp_78) and (_coconut.isinstance(_coconut_case_match_to_2, _Column)):  #539 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_self_match(_Column, _coconut_case_match_to_2)  # type: _coconut.bool  #539 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #539 (line in Coconut source)
                if _coconut_case_match_check_2:  #539 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #539 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #539 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_sentinel  #539 (line in Coconut source)
                        if _coconut_match_temp_81:  #539 (line in Coconut source)
                            _coconut_match_set_name_at_column = _coconut_case_match_to_2  #539 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #539 (line in Coconut source)
                        if _coconut_case_match_check_2:  #539 (line in Coconut source)
                            if _coconut_match_set_name_at_column is not _coconut_sentinel:  #539 (line in Coconut source)
                                at_column = _coconut_match_set_name_at_column  #539 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #539 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_sentinel  #539 (line in Coconut source)
                        if not _coconut_match_temp_81:  #539 (line in Coconut source)
                            _coconut_match_temp_82 = _coconut.getattr(_Column, '__match_args__', ())  # type: _coconut.typing.Any  #539 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_82, _coconut.tuple):  #539 (line in Coconut source)
                                raise _coconut.TypeError("_Column.__match_args__ must be a tuple")  #539 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_82) < 1:  #539 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Column' only supports %s)" % (_coconut.len(_coconut_match_temp_82),))  #539 (line in Coconut source)
                            _coconut_match_temp_83 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_82[0], _coconut_sentinel)  #539 (line in Coconut source)
                            if _coconut_match_temp_83 is not _coconut_sentinel:  #539 (line in Coconut source)
                                _coconut_match_set_name_at_column = _coconut_match_temp_83  #539 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #539 (line in Coconut source)
                        if _coconut_case_match_check_2:  #539 (line in Coconut source)
                            if _coconut_match_set_name_at_column is not _coconut_sentinel:  #539 (line in Coconut source)
                                at_column = _coconut_match_set_name_at_column  #539 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #539 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc, _push(item, at_column(cc), rest), out)  #540 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #541 (line in Coconut source)
        if TYPE_CHECKING:  #541 (line in Coconut source)
            at_nesting = _coconut_sentinel  #541 (line in Coconut source)
        _coconut_match_temp_84 = _Nesting  #541 (line in Coconut source)
        _coconut_match_temp_85 = _coconut.getattr(_coconut_match_temp_84, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_84)  #541 (line in Coconut source)
        _coconut_case_match_check_2 = True  #541 (line in Coconut source)
        if _coconut_case_match_check_2:  #541 (line in Coconut source)
            _coconut_case_match_check_2 = False  #541 (line in Coconut source)
            if not _coconut_case_match_check_2:  #541 (line in Coconut source)
                _coconut_match_set_name_at_nesting = _coconut_sentinel  #541 (line in Coconut source)
                if (_coconut_match_temp_85) and (_coconut.isinstance(_coconut_case_match_to_2, _Nesting)):  #541 (line in Coconut source)
                    if TYPE_CHECKING:  #541 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_case_match_to_2  #541 (line in Coconut source)
                    else:  #541 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #541 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_86) >= 1:  #541 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_match_temp_86[0]  #541 (line in Coconut source)
                        _coconut_match_temp_87 = (_coconut.len(_coconut_match_temp_86) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_86) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_86[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_86) == 1  #541 (line in Coconut source)
                        if _coconut_match_temp_87:  #541 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #541 (line in Coconut source)
                if _coconut_case_match_check_2:  #541 (line in Coconut source)
                    if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #541 (line in Coconut source)
                        at_nesting = _coconut_match_set_name_at_nesting  #541 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #541 (line in Coconut source)
                if (not _coconut_match_temp_85) and (_coconut.isinstance(_coconut_case_match_to_2, _Nesting)):  #541 (line in Coconut source)
                    _coconut_match_temp_88 = _coconut_self_match(_Nesting, _coconut_case_match_to_2)  # type: _coconut.bool  #541 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #541 (line in Coconut source)
                if _coconut_case_match_check_2:  #541 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #541 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #541 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_sentinel  #541 (line in Coconut source)
                        if _coconut_match_temp_88:  #541 (line in Coconut source)
                            _coconut_match_set_name_at_nesting = _coconut_case_match_to_2  #541 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #541 (line in Coconut source)
                        if _coconut_case_match_check_2:  #541 (line in Coconut source)
                            if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #541 (line in Coconut source)
                                at_nesting = _coconut_match_set_name_at_nesting  #541 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #541 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_sentinel  #541 (line in Coconut source)
                        if not _coconut_match_temp_88:  #541 (line in Coconut source)
                            _coconut_match_temp_89 = _coconut.getattr(_Nesting, '__match_args__', ())  # type: _coconut.typing.Any  #541 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_89, _coconut.tuple):  #541 (line in Coconut source)
                                raise _coconut.TypeError("_Nesting.__match_args__ must be a tuple")  #541 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_89) < 1:  #541 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Nesting' only supports %s)" % (_coconut.len(_coconut_match_temp_89),))  #541 (line in Coconut source)
                            _coconut_match_temp_90 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_89[0], _coconut_sentinel)  #541 (line in Coconut source)
                            if _coconut_match_temp_90 is not _coconut_sentinel:  #541 (line in Coconut source)
                                _coconut_match_set_name_at_nesting = _coconut_match_temp_90  #541 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #541 (line in Coconut source)
                        if _coconut_case_match_check_2:  #541 (line in Coconut source)
                            if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #541 (line in Coconut source)
                                at_nesting = _coconut_match_set_name_at_nesting  #541 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #541 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc, _push(item, at_nesting(i), rest), out)  #542 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #543 (line in Coconut source)
        if TYPE_CHECKING:  #543 (line in Coconut source)
            at_width = _coconut_sentinel  #543 (line in Coconut source)
        _coconut_match_temp_91 = _WithPageWidth  #543 (line in Coconut source)
        _coconut_match_temp_92 = _coconut.getattr(_coconut_match_temp_91, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_91, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_91)  #543 (line in Coconut source)
        _coconut_case_match_check_2 = True  #543 (line in Coconut source)
        if _coconut_case_match_check_2:  #543 (line in Coconut source)
            _coconut_case_match_check_2 = False  #543 (line in Coconut source)
            if not _coconut_case_match_check_2:  #543 (line in Coconut source)
                _coconut_match_set_name_at_width = _coconut_sentinel  #543 (line in Coconut source)
                if (_coconut_match_temp_92) and (_coconut.isinstance(_coconut_case_match_to_2, _WithPageWidth)):  #543 (line in Coconut source)
                    if TYPE_CHECKING:  #543 (line in Coconut source)
                        _coconut_match_temp_93 = _coconut_case_match_to_2  #543 (line in Coconut source)
                    else:  #543 (line in Coconut source)
                        _coconut_match_temp_93 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #543 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_93) >= 1:  #543 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_match_temp_93[0]  #543 (line in Coconut source)
                        _coconut_match_temp_94 = (_coconut.len(_coconut_match_temp_93) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_93) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_93[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_93) == 1  #543 (line in Coconut source)
                        if _coconut_match_temp_94:  #543 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #543 (line in Coconut source)
                if _coconut_case_match_check_2:  #543 (line in Coconut source)
                    if _coconut_match_set_name_at_width is not _coconut_sentinel:  #543 (line in Coconut source)
                        at_width = _coconut_match_set_name_at_width  #543 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #543 (line in Coconut source)
                if (not _coconut_match_temp_92) and (_coconut.isinstance(_coconut_case_match_to_2, _WithPageWidth)):  #543 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_self_match(_WithPageWidth, _coconut_case_match_to_2)  # type: _coconut.bool  #543 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #543 (line in Coconut source)
                if _coconut_case_match_check_2:  #543 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #543 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #543 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_sentinel  #543 (line in Coconut source)
                        if _coconut_match_temp_95:  #543 (line in Coconut source)
                            _coconut_match_set_name_at_width = _coconut_case_match_to_2  #543 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #543 (line in Coconut source)
                        if _coconut_case_match_check_2:  #543 (line in Coconut source)
                            if _coconut_match_set_name_at_width is not _coconut_sentinel:  #543 (line in Coconut source)
                                at_width = _coconut_match_set_name_at_width  #543 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #543 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_sentinel  #543 (line in Coconut source)
                        if not _coconut_match_temp_95:  #543 (line in Coconut source)
                            _coconut_match_temp_96 = _coconut.getattr(_WithPageWidth, '__match_args__', ())  # type: _coconut.typing.Any  #543 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_96, _coconut.tuple):  #543 (line in Coconut source)
                                raise _coconut.TypeError("_WithPageWidth.__match_args__ must be a tuple")  #543 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_96) < 1:  #543 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_WithPageWidth' only supports %s)" % (_coconut.len(_coconut_match_temp_96),))  #543 (line in Coconut source)
                            _coconut_match_temp_97 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_96[0], _coconut_sentinel)  #543 (line in Coconut source)
                            if _coconut_match_temp_97 is not _coconut_sentinel:  #543 (line in Coconut source)
                                _coconut_match_set_name_at_width = _coconut_match_temp_97  #543 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #543 (line in Coconut source)
                        if _coconut_case_match_check_2:  #543 (line in Coconut source)
                            if _coconut_match_set_name_at_width is not _coconut_sentinel:  #543 (line in Coconut source)
                                at_width = _coconut_match_set_name_at_width  #543 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #543 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc, _push(item, at_width((Unbounded() if page is None else page)), rest), out)  #544 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #545 (line in Coconut source)
        if TYPE_CHECKING:  #545 (line in Coconut source)
            ann = _coconut_sentinel  #545 (line in Coconut source)
            annotated = _coconut_sentinel  #545 (line in Coconut source)
        _coconut_match_temp_98 = _Annotated  #545 (line in Coconut source)
        _coconut_match_temp_99 = _coconut.getattr(_coconut_match_temp_98, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_98, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_98)  #545 (line in Coconut source)
        _coconut_case_match_check_2 = True  #545 (line in Coconut source)
        if _coconut_case_match_check_2:  #545 (line in Coconut source)
            _coconut_case_match_check_2 = False  #545 (line in Coconut source)
            if not _coconut_case_match_check_2:  #545 (line in Coconut source)
                _coconut_match_set_name_ann = _coconut_sentinel  #545 (line in Coconut source)
                _coconut_match_set_name_annotated = _coconut_sentinel  #545 (line in Coconut source)
                if (_coconut_match_temp_99) and (_coconut.isinstance(_coconut_case_match_to_2, _Annotated)):  #545 (line in Coconut source)
                    if TYPE_CHECKING:  #545 (line in Coconut source)
                        _coconut_match_temp_100 = _coconut_case_match_to_2  #545 (line in Coconut source)
                    else:  #545 (line in Coconut source)
                        _coconut_match_temp_100 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #545 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_100) >= 2:  #545 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_match_temp_100[0]  #545 (line in Coconut source)
                        _coconut_match_set_name_annotated = _coconut_match_temp_100[1]  #545 (line in Coconut source)
                        _coconut_match_temp_101 = (_coconut.len(_coconut_match_temp_100) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_100) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_100[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_100) == 2  #545 (line in Coconut source)
                        if _coconut_match_temp_101:  #545 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #545 (line in Coconut source)
                if _coconut_case_match_check_2:  #545 (line in Coconut source)
                    if _coconut_match_set_name_ann is not _coconut_sentinel:  #545 (line in Coconut source)
                        ann = _coconut_match_set_name_ann  #545 (line in Coconut source)
                    if _coconut_match_set_name_annotated is not _coconut_sentinel:  #545 (line in Coconut source)
                        annotated = _coconut_match_set_name_annotated  #545 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #545 (line in Coconut source)
                if (not _coconut_match_temp_99) and (_coconut.isinstance(_coconut_case_match_to_2, _Annotated)):  #545 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut_self_match(_Annotated, _coconut_case_match_to_2)  # type: _coconut.bool  #545 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #545 (line in Coconut source)
                if _coconut_case_match_check_2:  #545 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #545 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #545 (line in Coconut source)
                        if _coconut_match_temp_102:  #545 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Annotated' only supports 1)")  #545 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #545 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #545 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_sentinel  #545 (line in Coconut source)
                        _coconut_match_set_name_annotated = _coconut_sentinel  #545 (line in Coconut source)
                        if not _coconut_match_temp_102:  #545 (line in Coconut source)
                            _coconut_match_temp_103 = _coconut.getattr(_Annotated, '__match_args__', ())  # type: _coconut.typing.Any  #545 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_103, _coconut.tuple):  #545 (line in Coconut source)
                                raise _coconut.TypeError("_Annotated.__match_args__ must be a tuple")  #545 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_103) < 2:  #545 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Annotated' only supports %s)" % (_coconut.len(_coconut_match_temp_103),))  #545 (line in Coconut source)
                            _coconut_match_temp_104 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_103[0], _coconut_sentinel)  #545 (line in Coconut source)
                            _coconut_match_temp_105 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_103[1], _coconut_sentinel)  #545 (line in Coconut source)
                            if (_coconut_match_temp_104 is not _coconut_sentinel) and (_coconut_match_temp_105 is not _coconut_sentinel):  #545 (line in Coconut source)
                                _coconut_match_set_name_ann = _coconut_match_temp_104  #545 (line in Coconut source)
                                _coconut_match_set_name_annotated = _coconut_match_temp_105  #545 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #545 (line in Coconut source)
                        if _coconut_case_match_check_2:  #545 (line in Coconut source)
                            if _coconut_match_set_name_ann is not _coconut_sentinel:  #545 (line in Coconut source)
                                ann = _coconut_match_set_name_ann  #545 (line in Coconut source)
                            if _coconut_match_set_name_annotated is not _coconut_sentinel:  #545 (line in Coconut source)
                                annotated = _coconut_match_set_name_annotated  #545 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #545 (line in Coconut source)
            _coconut_where_anns_0 = alter(ann)  #547 (line in Coconut source)
            return _best(page, nl, cc, _push(item, annotated, (_Undo(len(_coconut_where_anns_0)), rest)), reduce(lambda acc, a: (SAnnPush(a), acc), _coconut_where_anns_0, out))  #546 (line in Coconut source)

    if _coconut_case_match_check_2 is False:  #548 (line in Coconut source)
        if TYPE_CHECKING:  #548 (line in Coconut source)
            func = _coconut_sentinel  #548 (line in Coconut source)
            altered = _coconut_sentinel  #548 (line in Coconut source)
        _coconut_match_temp_106 = _Alter  #548 (line in Coconut source)
        _coconut_match_temp_107 = _coconut.getattr(_coconut_match_temp_106, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_106, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_106)  #548 (line in Coconut source)
        _coconut_case_match_check_2 = True  #548 (line in Coconut source)
        if _coconut_case_match_check_2:  #548 (line in Coconut source)
            _coconut_case_match_check_2 = False  #548 (line in Coconut source)
            if not _coconut_case_match_check_2:  #548 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #548 (line in Coconut source)
                _coconut_match_set_name_altered = _coconut_sentinel  #548 (line in Coconut source)
                if (_coconut_match_temp_107) and (_coconut.isinstance(_coconut_case_match_to_2, _Alter)):  #548 (line in Coconut source)
                    if TYPE_CHECKING:  #548 (line in Coconut source)
                        _coconut_match_temp_108 = _coconut_case_match_to_2  #548 (line in Coconut source)
                    else:  #548 (line in Coconut source)
                        _coconut_match_temp_108 = _coconut_tuple_getitem(_coconut_case_match_to_2, _coconut_all_fields)  #548 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_108) >= 2:  #548 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_108[0]  #548 (line in Coconut source)
                        _coconut_match_set_name_altered = _coconut_match_temp_108[1]  #548 (line in Coconut source)
                        _coconut_match_temp_109 = (_coconut.len(_coconut_match_temp_108) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_108) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_match_temp_108[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_match_temp_108) == 2  #548 (line in Coconut source)
                        if _coconut_match_temp_109:  #548 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #548 (line in Coconut source)
                if _coconut_case_match_check_2:  #548 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #548 (line in Coconut source)
                        func = _coconut_match_set_name_func  #548 (line in Coconut source)
                    if _coconut_match_set_name_altered is not _coconut_sentinel:  #548 (line in Coconut source)
                        altered = _coconut_match_set_name_altered  #548 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #548 (line in Coconut source)
                if (not _coconut_match_temp_107) and (_coconut.isinstance(_coconut_case_match_to_2, _Alter)):  #548 (line in Coconut source)
                    _coconut_match_temp_110 = _coconut_self_match(_Alter, _coconut_case_match_to_2)  # type: _coconut.bool  #548 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #548 (line in Coconut source)
                if _coconut_case_match_check_2:  #548 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #548 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #548 (line in Coconut source)
                        if _coconut_match_temp_110:  #548 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alter' only supports 1)")  #548 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #548 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #548 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_sentinel  #548 (line in Coconut source)
                        _coconut_match_set_name_altered = _coconut_sentinel  #548 (line in Coconut source)
                        if not _coconut_match_temp_110:  #548 (line in Coconut source)
                            _coconut_match_temp_111 = _coconut.getattr(_Alter, '__match_args__', ())  # type: _coconut.typing.Any  #548 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_111, _coconut.tuple):  #548 (line in Coconut source)
                                raise _coconut.TypeError("_Alter.__match_args__ must be a tuple")  #548 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_111) < 2:  #548 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alter' only supports %s)" % (_coconut.len(_coconut_match_temp_111),))  #548 (line in Coconut source)
                            _coconut_match_temp_112 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_111[0], _coconut_sentinel)  #548 (line in Coconut source)
                            _coconut_match_temp_113 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_111[1], _coconut_sentinel)  #548 (line in Coconut source)
                            if (_coconut_match_temp_112 is not _coconut_sentinel) and (_coconut_match_temp_113 is not _coconut_sentinel):  #548 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_112  #548 (line in Coconut source)
                                _coconut_match_set_name_altered = _coconut_match_temp_113  #548 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #548 (line in Coconut source)
                        if _coconut_case_match_check_2:  #548 (line in Coconut source)
                            if _coconut_match_set_name_func is not _coconut_sentinel:  #548 (line in Coconut source)
                                func = _coconut_match_set_name_func  #548 (line in Coconut source)
                            if _coconut_match_set_name_altered is not _coconut_sentinel:  #548 (line in Coconut source)
                                altered = _coconut_match_set_name_altered  #548 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #548 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc, (_Item(i, flat, lambda a: [b for z in func(a) for b in alter(z)], altered), rest), out)  #549 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #552 (line in Coconut source)
        raise ValueError("layout: a document that cannot be flattened was laid out flat")  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_item)  #522 (line in Coconut source)


def _choose(page: _coconut.typing.Optional[PageWidth], nl: int, cc: int, item: _Item, x: Doc, y: Doc, rest: T.Any) -> T.Any:  #556 (line in Coconut source)
# x flattened if it (and the rest of its line) fits, else y
    _coconut_where_flat_stack_0 = (_Item(item.indent, True, item.alter, x), rest)  #559 (line in Coconut source)


    return _coconut_where_flat_stack_0 if page is not None and _fits(page, _limit(page, nl), ((cc, _coconut_where_flat_stack_0), ())) else _push(item, y, rest)  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  #556 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def _fits(page: PageWidth, limit: float, states: T.Any) -> bool:  #562 (line in Coconut source)
    """
    Whether one of the states, (column, stack), reaches the end of its line
    (or of the document) by the column limit. A choice in break mode adds
    both of its alternatives, the flat one first.
    """  #567 (line in Coconut source)
    while True:  #562 (line in Coconut source)
        if not states:  #568 (line in Coconut source)
            return False  #569 (line in Coconut source)
        (cc, stack), others = states  #570 (line in Coconut source)
        if cc > limit:  #571 (line in Coconut source)
            try:  #572 (line in Coconut source)
                _coconut_tre_check_0 = _fits is _coconut_recursive_func_3  #572 (line in Coconut source)
            except _coconut.NameError:  #572 (line in Coconut source)
                _coconut_tre_check_0 = False  #572 (line in Coconut source)
            if _coconut_tre_check_0:  #572 (line in Coconut source)
                (page, limit, states,) = (page, limit, others,)  #572 (line in Coconut source)
                continue  #572 (line in Coconut source)
            else:  #572 (line in Coconut source)
                return _coconut_tail_call(_fits, page, limit, others)  #572 (line in Coconut source)

        if not stack:  #573 (line in Coconut source)
            return True  #574 (line in Coconut source)
        top, rest = stack  #575 (line in Coconut source)
        if (isinstance)(top, _Undo):  #576 (line in Coconut source)
            try:  #577 (line in Coconut source)
                _coconut_tre_check_0 = _fits is _coconut_recursive_func_3  #577 (line in Coconut source)
            except _coconut.NameError:  #577 (line in Coconut source)
                _coconut_tre_check_0 = False  #577 (line in Coconut source)
            if _coconut_tre_check_0:  #577 (line in Coconut source)
                (page, limit, states,) = (page, limit, ((cc, rest), others),)  #577 (line in Coconut source)
                continue  #577 (line in Coconut source)
            else:  #577 (line in Coconut source)
                return _coconut_tail_call(_fits, page, limit, ((cc, rest), others))  #577 (line in Coconut source)

        return _coconut_tail_call(_fits_item, page, limit, cc, top, rest, others)  #578 (line in Coconut source)
        return None  #562 (line in Coconut source)


_coconut_recursive_func_3 = _fits  #562 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits)  #562 (line in Coconut source)


@_coconut_tco  #581 (line in Coconut source)
def _child(page: PageWidth, cc: int, item: _Item) -> T.Any:  #581 (line in Coconut source)
    _coconut_case_match_to_3 = item.doc  #581 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #583 (line in Coconut source)
    if TYPE_CHECKING:  #583 (line in Coconut source)
        default = _coconut_sentinel  #583 (line in Coconut source)
        flat_doc = _coconut_sentinel  #583 (line in Coconut source)
    _coconut_match_temp_114 = _FlatAlt  #583 (line in Coconut source)
    _coconut_match_temp_115 = _coconut.getattr(_coconut_match_temp_114, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_114, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_114)  #583 (line in Coconut source)
    _coconut_case_match_check_3 = True  #583 (line in Coconut source)
    if _coconut_case_match_check_3:  #583 (line in Coconut source)
        _coconut_case_match_check_3 = False  #583 (line in Coconut source)
        if not _coconut_case_match_check_3:  #583 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_sentinel  #583 (line in Coconut source)
            _coconut_match_set_name_flat_doc = _coconut_sentinel  #583 (line in Coconut source)
            if (_coconut_match_temp_115) and (_coconut.isinstance(_coconut_case_match_to_3, _FlatAlt)):  #583 (line in Coconut source)
                if TYPE_CHECKING:  #583 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_case_match_to_3  #583 (line in Coconut source)
                else:  #583 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #583 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_116) >= 2:  #583 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_match_temp_116[0]  #583 (line in Coconut source)
                    _coconut_match_set_name_flat_doc = _coconut_match_temp_116[1]  #583 (line in Coconut source)
                    _coconut_match_temp_117 = (_coconut.len(_coconut_match_temp_116) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_116) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_116[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_116) == 2  #583 (line in Coconut source)
                    if _coconut_match_temp_117:  #583 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #583 (line in Coconut source)
            if _coconut_case_match_check_3:  #583 (line in Coconut source)
                if _coconut_match_set_name_default is not _coconut_sentinel:  #583 (line in Coconut source)
                    default = _coconut_match_set_name_default  #583 (line in Coconut source)
                if _coconut_match_set_name_flat_doc is not _coconut_sentinel:  #583 (line in Coconut source)
                    flat_doc = _coconut_match_set_name_flat_doc  #583 (line in Coconut source)

        if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #583 (line in Coconut source)
            if (not _coconut_match_temp_115) and (_coconut.isinstance(_coconut_case_match_to_3, _FlatAlt)):  #583 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_self_match(_FlatAlt, _coconut_case_match_to_3)  # type: _coconut.bool  #583 (line in Coconut source)
                _coconut_case_match_check_3 = True  #583 (line in Coconut source)
            if _coconut_case_match_check_3:  #583 (line in Coconut source)
                _coconut_case_match_check_3 = False  #583 (line in Coconut source)
                if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #583 (line in Coconut source)
                    if _coconut_match_temp_118:  #583 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FlatAlt' only supports 1)")  #583 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #583 (line in Coconut source)

                if not _coconut_case_match_check_3:  #583 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_sentinel  #583 (line in Coconut source)
                    _coconut_match_set_name_flat_doc = _coconut_sentinel  #583 (line in Coconut source)
                    if not _coconut_match_temp_118:  #583 (line in Coconut source)
                        _coconut_match_temp_119 = _coconut.getattr(_FlatAlt, '__match_args__', ())  # type: _coconut.typing.Any  #583 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_119, _coconut.tuple):  #583 (line in Coconut source)
                            raise _coconut.TypeError("_FlatAlt.__match_args__ must be a tuple")  #583 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_119) < 2:  #583 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FlatAlt' only supports %s)" % (_coconut.len(_coconut_match_temp_119),))  #583 (line in Coconut source)
                        _coconut_match_temp_120 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_119[0], _coconut_sentinel)  #583 (line in Coconut source)
                        _coconut_match_temp_121 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_119[1], _coconut_sentinel)  #583 (line in Coconut source)
                        if (_coconut_match_temp_120 is not _coconut_sentinel) and (_coconut_match_temp_121 is not _coconut_sentinel):  #583 (line in Coconut source)
                            _coconut_match_set_name_default = _coconut_match_temp_120  #583 (line in Coconut source)
                            _coconut_match_set_name_flat_doc = _coconut_match_temp_121  #583 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #583 (line in Coconut source)
                    if _coconut_case_match_check_3:  #583 (line in Coconut source)
                        if _coconut_match_set_name_default is not _coconut_sentinel:  #583 (line in Coconut source)
                            default = _coconut_match_set_name_default  #583 (line in Coconut source)
                        if _coconut_match_set_name_flat_doc is not _coconut_sentinel:  #583 (line in Coconut source)
                            flat_doc = _coconut_match_set_name_flat_doc  #583 (line in Coconut source)




    if _coconut_case_match_check_3 is True:  #583 (line in Coconut source)
        return flat_doc if item.flat else default  #584 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #585 (line in Coconut source)
        if TYPE_CHECKING:  #585 (line in Coconut source)
            nested = _coconut_sentinel  #585 (line in Coconut source)
        _coconut_match_temp_122 = _Nest  #585 (line in Coconut source)
        _coconut_match_temp_123 = _coconut.getattr(_coconut_match_temp_122, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_122, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_122)  #585 (line in Coconut source)
        _coconut_case_match_check_3 = True  #585 (line in Coconut source)
        if _coconut_case_match_check_3:  #585 (line in Coconut source)
            _coconut_case_match_check_3 = False  #585 (line in Coconut source)
            if not _coconut_case_match_check_3:  #585 (line in Coconut source)
                _coconut_match_set_name_nested = _coconut_sentinel  #585 (line in Coconut source)
                if (_coconut_match_temp_123) and (_coconut.isinstance(_coconut_case_match_to_3, _Nest)):  #585 (line in Coconut source)
                    if TYPE_CHECKING:  #585 (line in Coconut source)
                        _coconut_match_temp_124 = _coconut_case_match_to_3  #585 (line in Coconut source)
                    else:  #585 (line in Coconut source)
                        _coconut_match_temp_124 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #585 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_124) >= 2:  #585 (line in Coconut source)
                        _coconut_match_set_name_nested = _coconut_match_temp_124[1]  #585 (line in Coconut source)
                        _coconut_match_temp_125 = (_coconut.len(_coconut_match_temp_124) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_124) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_124[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_124) == 2  #585 (line in Coconut source)
                        if _coconut_match_temp_125:  #585 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #585 (line in Coconut source)
                if _coconut_case_match_check_3:  #585 (line in Coconut source)
                    if _coconut_match_set_name_nested is not _coconut_sentinel:  #585 (line in Coconut source)
                        nested = _coconut_match_set_name_nested  #585 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #585 (line in Coconut source)
                if (not _coconut_match_temp_123) and (_coconut.isinstance(_coconut_case_match_to_3, _Nest)):  #585 (line in Coconut source)
                    _coconut_match_temp_126 = _coconut_self_match(_Nest, _coconut_case_match_to_3)  # type: _coconut.bool  #585 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #585 (line in Coconut source)
                if _coconut_case_match_check_3:  #585 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #585 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #585 (line in Coconut source)
                        if _coconut_match_temp_126:  #585 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports 1)")  #585 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #585 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #585 (line in Coconut source)
                        _coconut_match_set_name_nested = _coconut_sentinel  #585 (line in Coconut source)
                        if not _coconut_match_temp_126:  #585 (line in Coconut source)
                            _coconut_match_temp_127 = _coconut.getattr(_Nest, '__match_args__', ())  # type: _coconut.typing.Any  #585 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_127, _coconut.tuple):  #585 (line in Coconut source)
                                raise _coconut.TypeError("_Nest.__match_args__ must be a tuple")  #585 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_127) < 2:  #585 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports %s)" % (_coconut.len(_coconut_match_temp_127),))  #585 (line in Coconut source)
                            _coconut_match_temp_128 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_127[0], _coconut_sentinel)  #585 (line in Coconut source)
                            _coconut_match_temp_129 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_127[1], _coconut_sentinel)  #585 (line in Coconut source)
                            if (_coconut_match_temp_128 is not _coconut_sentinel) and (_coconut_match_temp_129 is not _coconut_sentinel):  #585 (line in Coconut source)
                                _coconut_match_set_name_nested = _coconut_match_temp_129  #585 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #585 (line in Coconut source)
                        if _coconut_case_match_check_3:  #585 (line in Coconut source)
                            if _coconut_match_set_name_nested is not _coconut_sentinel:  #585 (line in Coconut source)
                                nested = _coconut_match_set_name_nested  #585 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #585 (line in Coconut source)
            return nested  #586 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #587 (line in Coconut source)
        if TYPE_CHECKING:  #587 (line in Coconut source)
            at_column = _coconut_sentinel  #587 (line in Coconut source)
        _coconut_match_temp_130 = _Column  #587 (line in Coconut source)
        _coconut_match_temp_131 = _coconut.getattr(_coconut_match_temp_130, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_130, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_130)  #587 (line in Coconut source)
        _coconut_case_match_check_3 = True  #587 (line in Coconut source)
        if _coconut_case_match_check_3:  #587 (line in Coconut source)
            _coconut_case_match_check_3 = False  #587 (line in Coconut source)
            if not _coconut_case_match_check_3:  #587 (line in Coconut source)
                _coconut_match_set_name_at_column = _coconut_sentinel  #587 (line in Coconut source)
                if (_coconut_match_temp_131) and (_coconut.isinstance(_coconut_case_match_to_3, _Column)):  #587 (line in Coconut source)
                    if TYPE_CHECKING:  #587 (line in Coconut source)
                        _coconut_match_temp_132 = _coconut_case_match_to_3  #587 (line in Coconut source)
                    else:  #587 (line in Coconut source)
                        _coconut_match_temp_132 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #587 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_132) >= 1:  #587 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_match_temp_132[0]  #587 (line in Coconut source)
                        _coconut_match_temp_133 = (_coconut.len(_coconut_match_temp_132) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_132) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_132[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_132) == 1  #587 (line in Coconut source)
                        if _coconut_match_temp_133:  #587 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #587 (line in Coconut source)
                if _coconut_case_match_check_3:  #587 (line in Coconut source)
                    if _coconut_match_set_name_at_column is not _coconut_sentinel:  #587 (line in Coconut source)
                        at_column = _coconut_match_set_name_at_column  #587 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #587 (line in Coconut source)
                if (not _coconut_match_temp_131) and (_coconut.isinstance(_coconut_case_match_to_3, _Column)):  #587 (line in Coconut source)
                    _coconut_match_temp_134 = _coconut_self_match(_Column, _coconut_case_match_to_3)  # type: _coconut.bool  #587 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #587 (line in Coconut source)
                if _coconut_case_match_check_3:  #587 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #587 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #587 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_sentinel  #587 (line in Coconut source)
                        if _coconut_match_temp_134:  #587 (line in Coconut source)
                            _coconut_match_set_name_at_column = _coconut_case_match_to_3  #587 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #587 (line in Coconut source)
                        if _coconut_case_match_check_3:  #587 (line in Coconut source)
                            if _coconut_match_set_name_at_column is not _coconut_sentinel:  #587 (line in Coconut source)
                                at_column = _coconut_match_set_name_at_column  #587 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #587 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_sentinel  #587 (line in Coconut source)
                        if not _coconut_match_temp_134:  #587 (line in Coconut source)
                            _coconut_match_temp_135 = _coconut.getattr(_Column, '__match_args__', ())  # type: _coconut.typing.Any  #587 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_135, _coconut.tuple):  #587 (line in Coconut source)
                                raise _coconut.TypeError("_Column.__match_args__ must be a tuple")  #587 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_135) < 1:  #587 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Column' only supports %s)" % (_coconut.len(_coconut_match_temp_135),))  #587 (line in Coconut source)
                            _coconut_match_temp_136 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_135[0], _coconut_sentinel)  #587 (line in Coconut source)
                            if _coconut_match_temp_136 is not _coconut_sentinel:  #587 (line in Coconut source)
                                _coconut_match_set_name_at_column = _coconut_match_temp_136  #587 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #587 (line in Coconut source)
                        if _coconut_case_match_check_3:  #587 (line in Coconut source)
                            if _coconut_match_set_name_at_column is not _coconut_sentinel:  #587 (line in Coconut source)
                                at_column = _coconut_match_set_name_at_column  #587 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #587 (line in Coconut source)
            return _coconut_tail_call(at_column, cc)  #588 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #589 (line in Coconut source)
        if TYPE_CHECKING:  #589 (line in Coconut source)
            at_nesting = _coconut_sentinel  #589 (line in Coconut source)
        _coconut_match_temp_137 = _Nesting  #589 (line in Coconut source)
        _coconut_match_temp_138 = _coconut.getattr(_coconut_match_temp_137, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_137, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_137)  #589 (line in Coconut source)
        _coconut_case_match_check_3 = True  #589 (line in Coconut source)
        if _coconut_case_match_check_3:  #589 (line in Coconut source)
            _coconut_case_match_check_3 = False  #589 (line in Coconut source)
            if not _coconut_case_match_check_3:  #589 (line in Coconut source)
                _coconut_match_set_name_at_nesting = _coconut_sentinel  #589 (line in Coconut source)
                if (_coconut_match_temp_138) and (_coconut.isinstance(_coconut_case_match_to_3, _Nesting)):  #589 (line in Coconut source)
                    if TYPE_CHECKING:  #589 (line in Coconut source)
                        _coconut_match_temp_139 = _coconut_case_match_to_3  #589 (line in Coconut source)
                    else:  #589 (line in Coconut source)
                        _coconut_match_temp_139 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #589 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_139) >= 1:  #589 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_match_temp_139[0]  #589 (line in Coconut source)
                        _coconut_match_temp_140 = (_coconut.len(_coconut_match_temp_139) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_139) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_139[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_139) == 1  #589 (line in Coconut source)
                        if _coconut_match_temp_140:  #589 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #589 (line in Coconut source)
                if _coconut_case_match_check_3:  #589 (line in Coconut source)
                    if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #589 (line in Coconut source)
                        at_nesting = _coconut_match_set_name_at_nesting  #589 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #589 (line in Coconut source)
                if (not _coconut_match_temp_138) and (_coconut.isinstance(_coconut_case_match_to_3, _Nesting)):  #589 (line in Coconut source)
                    _coconut_match_temp_141 = _coconut_self_match(_Nesting, _coconut_case_match_to_3)  # type: _coconut.bool  #589 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #589 (line in Coconut source)
                if _coconut_case_match_check_3:  #589 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #589 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #589 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_sentinel  #589 (line in Coconut source)
                        if _coconut_match_temp_141:  #589 (line in Coconut source)
                            _coconut_match_set_name_at_nesting = _coconut_case_match_to_3  #589 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #589 (line in Coconut source)
                        if _coconut_case_match_check_3:  #589 (line in Coconut source)
                            if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #589 (line in Coconut source)
                                at_nesting = _coconut_match_set_name_at_nesting  #589 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #589 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_sentinel  #589 (line in Coconut source)
                        if not _coconut_match_temp_141:  #589 (line in Coconut source)
                            _coconut_match_temp_142 = _coconut.getattr(_Nesting, '__match_args__', ())  # type: _coconut.typing.Any  #589 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_142, _coconut.tuple):  #589 (line in Coconut source)
                                raise _coconut.TypeError("_Nesting.__match_args__ must be a tuple")  #589 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_142) < 1:  #589 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Nesting' only supports %s)" % (_coconut.len(_coconut_match_temp_142),))  #589 (line in Coconut source)
                            _coconut_match_temp_143 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_142[0], _coconut_sentinel)  #589 (line in Coconut source)
                            if _coconut_match_temp_143 is not _coconut_sentinel:  #589 (line in Coconut source)
                                _coconut_match_set_name_at_nesting = _coconut_match_temp_143  #589 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #589 (line in Coconut source)
                        if _coconut_case_match_check_3:  #589 (line in Coconut source)
                            if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #589 (line in Coconut source)
                                at_nesting = _coconut_match_set_name_at_nesting  #589 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #589 (line in Coconut source)
            return _coconut_tail_call(at_nesting, item.indent)  #590 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #591 (line in Coconut source)
        if TYPE_CHECKING:  #591 (line in Coconut source)
            at_width = _coconut_sentinel  #591 (line in Coconut source)
        _coconut_match_temp_144 = _WithPageWidth  #591 (line in Coconut source)
        _coconut_match_temp_145 = _coconut.getattr(_coconut_match_temp_144, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_144, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_144)  #591 (line in Coconut source)
        _coconut_case_match_check_3 = True  #591 (line in Coconut source)
        if _coconut_case_match_check_3:  #591 (line in Coconut source)
            _coconut_case_match_check_3 = False  #591 (line in Coconut source)
            if not _coconut_case_match_check_3:  #591 (line in Coconut source)
                _coconut_match_set_name_at_width = _coconut_sentinel  #591 (line in Coconut source)
                if (_coconut_match_temp_145) and (_coconut.isinstance(_coconut_case_match_to_3, _WithPageWidth)):  #591 (line in Coconut source)
                    if TYPE_CHECKING:  #591 (line in Coconut source)
                        _coconut_match_temp_146 = _coconut_case_match_to_3  #591 (line in Coconut source)
                    else:  #591 (line in Coconut source)
                        _coconut_match_temp_146 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #591 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_146) >= 1:  #591 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_match_temp_146[0]  #591 (line in Coconut source)
                        _coconut_match_temp_147 = (_coconut.len(_coconut_match_temp_146) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_146) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_146[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_146) == 1  #591 (line in Coconut source)
                        if _coconut_match_temp_147:  #591 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #591 (line in Coconut source)
                if _coconut_case_match_check_3:  #591 (line in Coconut source)
                    if _coconut_match_set_name_at_width is not _coconut_sentinel:  #591 (line in Coconut source)
                        at_width = _coconut_match_set_name_at_width  #591 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #591 (line in Coconut source)
                if (not _coconut_match_temp_145) and (_coconut.isinstance(_coconut_case_match_to_3, _WithPageWidth)):  #591 (line in Coconut source)
                    _coconut_match_temp_148 = _coconut_self_match(_WithPageWidth, _coconut_case_match_to_3)  # type: _coconut.bool  #591 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #591 (line in Coconut source)
                if _coconut_case_match_check_3:  #591 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #591 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #591 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_sentinel  #591 (line in Coconut source)
                        if _coconut_match_temp_148:  #591 (line in Coconut source)
                            _coconut_match_set_name_at_width = _coconut_case_match_to_3  #591 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #591 (line in Coconut source)
                        if _coconut_case_match_check_3:  #591 (line in Coconut source)
                            if _coconut_match_set_name_at_width is not _coconut_sentinel:  #591 (line in Coconut source)
                                at_width = _coconut_match_set_name_at_width  #591 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #591 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_sentinel  #591 (line in Coconut source)
                        if not _coconut_match_temp_148:  #591 (line in Coconut source)
                            _coconut_match_temp_149 = _coconut.getattr(_WithPageWidth, '__match_args__', ())  # type: _coconut.typing.Any  #591 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_149, _coconut.tuple):  #591 (line in Coconut source)
                                raise _coconut.TypeError("_WithPageWidth.__match_args__ must be a tuple")  #591 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_149) < 1:  #591 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_WithPageWidth' only supports %s)" % (_coconut.len(_coconut_match_temp_149),))  #591 (line in Coconut source)
                            _coconut_match_temp_150 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_149[0], _coconut_sentinel)  #591 (line in Coconut source)
                            if _coconut_match_temp_150 is not _coconut_sentinel:  #591 (line in Coconut source)
                                _coconut_match_set_name_at_width = _coconut_match_temp_150  #591 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #591 (line in Coconut source)
                        if _coconut_case_match_check_3:  #591 (line in Coconut source)
                            if _coconut_match_set_name_at_width is not _coconut_sentinel:  #591 (line in Coconut source)
                                at_width = _coconut_match_set_name_at_width  #591 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #591 (line in Coconut source)
            return _coconut_tail_call(at_width, page)  #592 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #593 (line in Coconut source)
        if TYPE_CHECKING:  #593 (line in Coconut source)
            annotated = _coconut_sentinel  #593 (line in Coconut source)
        _coconut_match_temp_151 = _Annotated  #593 (line in Coconut source)
        _coconut_match_temp_152 = _coconut.getattr(_coconut_match_temp_151, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_151, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_151)  #593 (line in Coconut source)
        _coconut_case_match_check_3 = True  #593 (line in Coconut source)
        if _coconut_case_match_check_3:  #593 (line in Coconut source)
            _coconut_case_match_check_3 = False  #593 (line in Coconut source)
            if not _coconut_case_match_check_3:  #593 (line in Coconut source)
                _coconut_match_set_name_annotated = _coconut_sentinel  #593 (line in Coconut source)
                if (_coconut_match_temp_152) and (_coconut.isinstance(_coconut_case_match_to_3, _Annotated)):  #593 (line in Coconut source)
                    if TYPE_CHECKING:  #593 (line in Coconut source)
                        _coconut_match_temp_153 = _coconut_case_match_to_3  #593 (line in Coconut source)
                    else:  #593 (line in Coconut source)
                        _coconut_match_temp_153 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #593 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_153) >= 2:  #593 (line in Coconut source)
                        _coconut_match_set_name_annotated = _coconut_match_temp_153[1]  #593 (line in Coconut source)
                        _coconut_match_temp_154 = (_coconut.len(_coconut_match_temp_153) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_153) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_153[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_153) == 2  #593 (line in Coconut source)
                        if _coconut_match_temp_154:  #593 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #593 (line in Coconut source)
                if _coconut_case_match_check_3:  #593 (line in Coconut source)
                    if _coconut_match_set_name_annotated is not _coconut_sentinel:  #593 (line in Coconut source)
                        annotated = _coconut_match_set_name_annotated  #593 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #593 (line in Coconut source)
                if (not _coconut_match_temp_152) and (_coconut.isinstance(_coconut_case_match_to_3, _Annotated)):  #593 (line in Coconut source)
                    _coconut_match_temp_155 = _coconut_self_match(_Annotated, _coconut_case_match_to_3)  # type: _coconut.bool  #593 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #593 (line in Coconut source)
                if _coconut_case_match_check_3:  #593 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #593 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #593 (line in Coconut source)
                        if _coconut_match_temp_155:  #593 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Annotated' only supports 1)")  #593 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #593 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #593 (line in Coconut source)
                        _coconut_match_set_name_annotated = _coconut_sentinel  #593 (line in Coconut source)
                        if not _coconut_match_temp_155:  #593 (line in Coconut source)
                            _coconut_match_temp_156 = _coconut.getattr(_Annotated, '__match_args__', ())  # type: _coconut.typing.Any  #593 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_156, _coconut.tuple):  #593 (line in Coconut source)
                                raise _coconut.TypeError("_Annotated.__match_args__ must be a tuple")  #593 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_156) < 2:  #593 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Annotated' only supports %s)" % (_coconut.len(_coconut_match_temp_156),))  #593 (line in Coconut source)
                            _coconut_match_temp_157 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_156[0], _coconut_sentinel)  #593 (line in Coconut source)
                            _coconut_match_temp_158 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_156[1], _coconut_sentinel)  #593 (line in Coconut source)
                            if (_coconut_match_temp_157 is not _coconut_sentinel) and (_coconut_match_temp_158 is not _coconut_sentinel):  #593 (line in Coconut source)
                                _coconut_match_set_name_annotated = _coconut_match_temp_158  #593 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #593 (line in Coconut source)
                        if _coconut_case_match_check_3:  #593 (line in Coconut source)
                            if _coconut_match_set_name_annotated is not _coconut_sentinel:  #593 (line in Coconut source)
                                annotated = _coconut_match_set_name_annotated  #593 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #593 (line in Coconut source)
            return annotated  #594 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #595 (line in Coconut source)
        if TYPE_CHECKING:  #595 (line in Coconut source)
            altered = _coconut_sentinel  #595 (line in Coconut source)
        _coconut_match_temp_159 = _Alter  #595 (line in Coconut source)
        _coconut_match_temp_160 = _coconut.getattr(_coconut_match_temp_159, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_159, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_159)  #595 (line in Coconut source)
        _coconut_case_match_check_3 = True  #595 (line in Coconut source)
        if _coconut_case_match_check_3:  #595 (line in Coconut source)
            _coconut_case_match_check_3 = False  #595 (line in Coconut source)
            if not _coconut_case_match_check_3:  #595 (line in Coconut source)
                _coconut_match_set_name_altered = _coconut_sentinel  #595 (line in Coconut source)
                if (_coconut_match_temp_160) and (_coconut.isinstance(_coconut_case_match_to_3, _Alter)):  #595 (line in Coconut source)
                    if TYPE_CHECKING:  #595 (line in Coconut source)
                        _coconut_match_temp_161 = _coconut_case_match_to_3  #595 (line in Coconut source)
                    else:  #595 (line in Coconut source)
                        _coconut_match_temp_161 = _coconut_tuple_getitem(_coconut_case_match_to_3, _coconut_all_fields)  #595 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_161) >= 2:  #595 (line in Coconut source)
                        _coconut_match_set_name_altered = _coconut_match_temp_161[1]  #595 (line in Coconut source)
                        _coconut_match_temp_162 = (_coconut.len(_coconut_match_temp_161) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_161) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_match_temp_161[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_match_temp_161) == 2  #595 (line in Coconut source)
                        if _coconut_match_temp_162:  #595 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #595 (line in Coconut source)
                if _coconut_case_match_check_3:  #595 (line in Coconut source)
                    if _coconut_match_set_name_altered is not _coconut_sentinel:  #595 (line in Coconut source)
                        altered = _coconut_match_set_name_altered  #595 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #595 (line in Coconut source)
                if (not _coconut_match_temp_160) and (_coconut.isinstance(_coconut_case_match_to_3, _Alter)):  #595 (line in Coconut source)
                    _coconut_match_temp_163 = _coconut_self_match(_Alter, _coconut_case_match_to_3)  # type: _coconut.bool  #595 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #595 (line in Coconut source)
                if _coconut_case_match_check_3:  #595 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #595 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #595 (line in Coconut source)
                        if _coconut_match_temp_163:  #595 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alter' only supports 1)")  #595 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #595 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #595 (line in Coconut source)
                        _coconut_match_set_name_altered = _coconut_sentinel  #595 (line in Coconut source)
                        if not _coconut_match_temp_163:  #595 (line in Coconut source)
                            _coconut_match_temp_164 = _coconut.getattr(_Alter, '__match_args__', ())  # type: _coconut.typing.Any  #595 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_164, _coconut.tuple):  #595 (line in Coconut source)
                                raise _coconut.TypeError("_Alter.__match_args__ must be a tuple")  #595 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_164) < 2:  #595 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alter' only supports %s)" % (_coconut.len(_coconut_match_temp_164),))  #595 (line in Coconut source)
                            _coconut_match_temp_165 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_164[0], _coconut_sentinel)  #595 (line in Coconut source)
                            _coconut_match_temp_166 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_164[1], _coconut_sentinel)  #595 (line in Coconut source)
                            if (_coconut_match_temp_165 is not _coconut_sentinel) and (_coconut_match_temp_166 is not _coconut_sentinel):  #595 (line in Coconut source)
                                _coconut_match_set_name_altered = _coconut_match_temp_166  #595 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #595 (line in Coconut source)
                        if _coconut_case_match_check_3:  #595 (line in Coconut source)
                            if _coconut_match_set_name_altered is not _coconut_sentinel:  #595 (line in Coconut source)
                                altered = _coconut_match_set_name_altered  #595 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #595 (line in Coconut source)
            return altered  #596 (line in Coconut source)
    return None  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_child)  #581 (line in Coconut source)


@_coconut_tco  #601 (line in Coconut source)
def _fits_item(page: PageWidth, limit: float, cc: int, item: _Item, rest: T.Any, others: T.Any) -> bool:  #601 (line in Coconut source)
    i, flat, _, doc = item  #602 (line in Coconut source)
    next_doc: T.Any = _child(page, cc, item)  #603 (line in Coconut source)
    _coconut_case_match_to_4 = doc  #604 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #605 (line in Coconut source)
    if TYPE_CHECKING:  #605 (line in Coconut source)
        t = _coconut_sentinel  #605 (line in Coconut source)
    _coconut_match_temp_167 = _Text  #605 (line in Coconut source)
    _coconut_match_temp_168 = _coconut.getattr(_coconut_match_temp_167, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_167, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_167)  #605 (line in Coconut source)
    _coconut_case_match_check_4 = True  #605 (line in Coconut source)
    if _coconut_case_match_check_4:  #605 (line in Coconut source)
        _coconut_case_match_check_4 = False  #605 (line in Coconut source)
        if not _coconut_case_match_check_4:  #605 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #605 (line in Coconut source)
            if (_coconut_match_temp_168) and (_coconut.isinstance(_coconut_case_match_to_4, _Text)):  #605 (line in Coconut source)
                if TYPE_CHECKING:  #605 (line in Coconut source)
                    _coconut_match_temp_169 = _coconut_case_match_to_4  #605 (line in Coconut source)
                else:  #605 (line in Coconut source)
                    _coconut_match_temp_169 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #605 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_169) >= 1:  #605 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_169[0]  #605 (line in Coconut source)
                    _coconut_match_temp_170 = (_coconut.len(_coconut_match_temp_169) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_169) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_169[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_169) == 1  #605 (line in Coconut source)
                    if _coconut_match_temp_170:  #605 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #605 (line in Coconut source)
            if _coconut_case_match_check_4:  #605 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #605 (line in Coconut source)
                    t = _coconut_match_set_name_t  #605 (line in Coconut source)

        if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #605 (line in Coconut source)
            if (not _coconut_match_temp_168) and (_coconut.isinstance(_coconut_case_match_to_4, _Text)):  #605 (line in Coconut source)
                _coconut_match_temp_171 = _coconut_self_match(_Text, _coconut_case_match_to_4)  # type: _coconut.bool  #605 (line in Coconut source)
                _coconut_case_match_check_4 = True  #605 (line in Coconut source)
            if _coconut_case_match_check_4:  #605 (line in Coconut source)
                _coconut_case_match_check_4 = False  #605 (line in Coconut source)
                if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #605 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #605 (line in Coconut source)
                    if _coconut_match_temp_171:  #605 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_case_match_to_4  #605 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #605 (line in Coconut source)
                    if _coconut_case_match_check_4:  #605 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #605 (line in Coconut source)
                            t = _coconut_match_set_name_t  #605 (line in Coconut source)

                if not _coconut_case_match_check_4:  #605 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #605 (line in Coconut source)
                    if not _coconut_match_temp_171:  #605 (line in Coconut source)
                        _coconut_match_temp_172 = _coconut.getattr(_Text, '__match_args__', ())  # type: _coconut.typing.Any  #605 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_172, _coconut.tuple):  #605 (line in Coconut source)
                            raise _coconut.TypeError("_Text.__match_args__ must be a tuple")  #605 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_172) < 1:  #605 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Text' only supports %s)" % (_coconut.len(_coconut_match_temp_172),))  #605 (line in Coconut source)
                        _coconut_match_temp_173 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_172[0], _coconut_sentinel)  #605 (line in Coconut source)
                        if _coconut_match_temp_173 is not _coconut_sentinel:  #605 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_173  #605 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #605 (line in Coconut source)
                    if _coconut_case_match_check_4:  #605 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #605 (line in Coconut source)
                            t = _coconut_match_set_name_t  #605 (line in Coconut source)




    if _coconut_case_match_check_4 is True:  #605 (line in Coconut source)
        return _coconut_tail_call(_fits, page, limit, ((cc + len(t), rest), others))  #606 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #607 (line in Coconut source)
        _coconut_match_temp_174 = _Line  #607 (line in Coconut source)
        _coconut_match_temp_175 = _coconut.getattr(_coconut_match_temp_174, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_174, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_174)  #607 (line in Coconut source)
        _coconut_case_match_check_4 = True  #607 (line in Coconut source)
        if _coconut_case_match_check_4:  #607 (line in Coconut source)
            _coconut_case_match_check_4 = False  #607 (line in Coconut source)
            if not _coconut_case_match_check_4:  #607 (line in Coconut source)
                if (_coconut_match_temp_175) and (_coconut.isinstance(_coconut_case_match_to_4, _Line)):  #607 (line in Coconut source)
                    _coconut_match_temp_176 = (_coconut_tuple_len(_coconut_case_match_to_4) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_4) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_4, i) == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_4) == 0  #607 (line in Coconut source)
                    if _coconut_match_temp_176:  #607 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #607 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #607 (line in Coconut source)
                if (not _coconut_match_temp_175) and (_coconut.isinstance(_coconut_case_match_to_4, _Line)):  #607 (line in Coconut source)
                    _coconut_match_temp_177 = _coconut_self_match(_Line, _coconut_case_match_to_4)  # type: _coconut.bool  #607 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #607 (line in Coconut source)
                if _coconut_case_match_check_4:  #607 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #607 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #607 (line in Coconut source)
                        if _coconut_match_temp_177:  #607 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #607 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #607 (line in Coconut source)
                        if not _coconut_match_temp_177:  #607 (line in Coconut source)
                            _coconut_match_temp_178 = _coconut.getattr(_Line, '__match_args__', ())  # type: _coconut.typing.Any  #607 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_178, _coconut.tuple):  #607 (line in Coconut source)
                                raise _coconut.TypeError("_Line.__match_args__ must be a tuple")  #607 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_178) < 0:  #607 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_Line' only supports %s)" % (_coconut.len(_coconut_match_temp_178),))  #607 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #607 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #607 (line in Coconut source)
            return not flat or _fits(page, limit, others)  #608 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #609 (line in Coconut source)
        _coconut_match_temp_179 = _Fail  #609 (line in Coconut source)
        _coconut_match_temp_180 = _coconut.getattr(_coconut_match_temp_179, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_179, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_179)  #609 (line in Coconut source)
        _coconut_case_match_check_4 = True  #609 (line in Coconut source)
        if _coconut_case_match_check_4:  #609 (line in Coconut source)
            _coconut_case_match_check_4 = False  #609 (line in Coconut source)
            if not _coconut_case_match_check_4:  #609 (line in Coconut source)
                if (_coconut_match_temp_180) and (_coconut.isinstance(_coconut_case_match_to_4, _Fail)):  #609 (line in Coconut source)
                    _coconut_match_temp_181 = (_coconut_tuple_len(_coconut_case_match_to_4) <= 0 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_case_match_to_4) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_case_match_to_4, i) == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut_tuple_len(_coconut_case_match_to_4) == 0  #609 (line in Coconut source)
                    if _coconut_match_temp_181:  #609 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #609 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #609 (line in Coconut source)
                if (not _coconut_match_temp_180) and (_coconut.isinstance(_coconut_case_match_to_4, _Fail)):  #609 (line in Coconut source)
                    _coconut_match_temp_182 = _coconut_self_match(_Fail, _coconut_case_match_to_4)  # type: _coconut.bool  #609 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #609 (line in Coconut source)
                if _coconut_case_match_check_4:  #609 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #609 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #609 (line in Coconut source)
                        if _coconut_match_temp_182:  #609 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #609 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #609 (line in Coconut source)
                        if not _coconut_match_temp_182:  #609 (line in Coconut source)
                            _coconut_match_temp_183 = _coconut.getattr(_Fail, '__match_args__', ())  # type: _coconut.typing.Any  #609 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_183, _coconut.tuple):  #609 (line in Coconut source)
                                raise _coconut.TypeError("_Fail.__match_args__ must be a tuple")  #609 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_183) < 0:  #609 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_Fail' only supports %s)" % (_coconut.len(_coconut_match_temp_183),))  #609 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #609 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #609 (line in Coconut source)
            return _coconut_tail_call(_fits, page, limit, others)  #610 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #611 (line in Coconut source)
        if TYPE_CHECKING:  #611 (line in Coconut source)
            left = _coconut_sentinel  #611 (line in Coconut source)
            right = _coconut_sentinel  #611 (line in Coconut source)
        _coconut_match_temp_184 = _Cat  #611 (line in Coconut source)
        _coconut_match_temp_185 = _coconut.getattr(_coconut_match_temp_184, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_184, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_184)  #611 (line in Coconut source)
        _coconut_case_match_check_4 = True  #611 (line in Coconut source)
        if _coconut_case_match_check_4:  #611 (line in Coconut source)
            _coconut_case_match_check_4 = False  #611 (line in Coconut source)
            if not _coconut_case_match_check_4:  #611 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #611 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #611 (line in Coconut source)
                if (_coconut_match_temp_185) and (_coconut.isinstance(_coconut_case_match_to_4, _Cat)):  #611 (line in Coconut source)
                    if TYPE_CHECKING:  #611 (line in Coconut source)
                        _coconut_match_temp_186 = _coconut_case_match_to_4  #611 (line in Coconut source)
                    else:  #611 (line in Coconut source)
                        _coconut_match_temp_186 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #611 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_186) >= 2:  #611 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_186[0]  #611 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_186[1]  #611 (line in Coconut source)
                        _coconut_match_temp_187 = (_coconut.len(_coconut_match_temp_186) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_186) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_186[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_186) == 2  #611 (line in Coconut source)
                        if _coconut_match_temp_187:  #611 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #611 (line in Coconut source)
                if _coconut_case_match_check_4:  #611 (line in Coconut source)
                    if _coconut_match_set_name_left is not _coconut_sentinel:  #611 (line in Coconut source)
                        left = _coconut_match_set_name_left  #611 (line in Coconut source)
                    if _coconut_match_set_name_right is not _coconut_sentinel:  #611 (line in Coconut source)
                        right = _coconut_match_set_name_right  #611 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #611 (line in Coconut source)
                if (not _coconut_match_temp_185) and (_coconut.isinstance(_coconut_case_match_to_4, _Cat)):  #611 (line in Coconut source)
                    _coconut_match_temp_188 = _coconut_self_match(_Cat, _coconut_case_match_to_4)  # type: _coconut.bool  #611 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #611 (line in Coconut source)
                if _coconut_case_match_check_4:  #611 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #611 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #611 (line in Coconut source)
                        if _coconut_match_temp_188:  #611 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Cat' only supports 1)")  #611 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #611 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #611 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #611 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #611 (line in Coconut source)
                        if not _coconut_match_temp_188:  #611 (line in Coconut source)
                            _coconut_match_temp_189 = _coconut.getattr(_Cat, '__match_args__', ())  # type: _coconut.typing.Any  #611 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_189, _coconut.tuple):  #611 (line in Coconut source)
                                raise _coconut.TypeError("_Cat.__match_args__ must be a tuple")  #611 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_189) < 2:  #611 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Cat' only supports %s)" % (_coconut.len(_coconut_match_temp_189),))  #611 (line in Coconut source)
                            _coconut_match_temp_190 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_189[0], _coconut_sentinel)  #611 (line in Coconut source)
                            _coconut_match_temp_191 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_189[1], _coconut_sentinel)  #611 (line in Coconut source)
                            if (_coconut_match_temp_190 is not _coconut_sentinel) and (_coconut_match_temp_191 is not _coconut_sentinel):  #611 (line in Coconut source)
                                _coconut_match_set_name_left = _coconut_match_temp_190  #611 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_191  #611 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #611 (line in Coconut source)
                        if _coconut_case_match_check_4:  #611 (line in Coconut source)
                            if _coconut_match_set_name_left is not _coconut_sentinel:  #611 (line in Coconut source)
                                left = _coconut_match_set_name_left  #611 (line in Coconut source)
                            if _coconut_match_set_name_right is not _coconut_sentinel:  #611 (line in Coconut source)
                                right = _coconut_match_set_name_right  #611 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #611 (line in Coconut source)
            return _coconut_tail_call(_fits, page, limit, ((cc, _push(item, left, _push(item, right, rest))), others))  #612 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #613 (line in Coconut source)
        if TYPE_CHECKING:  #613 (line in Coconut source)
            j = _coconut_sentinel  #613 (line in Coconut source)
        _coconut_match_temp_192 = _Nest  #613 (line in Coconut source)
        _coconut_match_temp_193 = _coconut.getattr(_coconut_match_temp_192, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_192, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_192)  #613 (line in Coconut source)
        _coconut_case_match_check_4 = True  #613 (line in Coconut source)
        if _coconut_case_match_check_4:  #613 (line in Coconut source)
            _coconut_case_match_check_4 = False  #613 (line in Coconut source)
            if not _coconut_case_match_check_4:  #613 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_sentinel  #613 (line in Coconut source)
                if (_coconut_match_temp_193) and (_coconut.isinstance(_coconut_case_match_to_4, _Nest)):  #613 (line in Coconut source)
                    if TYPE_CHECKING:  #613 (line in Coconut source)
                        _coconut_match_temp_194 = _coconut_case_match_to_4  #613 (line in Coconut source)
                    else:  #613 (line in Coconut source)
                        _coconut_match_temp_194 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #613 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_194) >= 2:  #613 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_194[0]  #613 (line in Coconut source)
                        _coconut_match_temp_195 = (_coconut.len(_coconut_match_temp_194) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_194) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_194[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_194) == 2  #613 (line in Coconut source)
                        if _coconut_match_temp_195:  #613 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #613 (line in Coconut source)
                if _coconut_case_match_check_4:  #613 (line in Coconut source)
                    if _coconut_match_set_name_j is not _coconut_sentinel:  #613 (line in Coconut source)
                        j = _coconut_match_set_name_j  #613 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #613 (line in Coconut source)
                if (not _coconut_match_temp_193) and (_coconut.isinstance(_coconut_case_match_to_4, _Nest)):  #613 (line in Coconut source)
                    _coconut_match_temp_196 = _coconut_self_match(_Nest, _coconut_case_match_to_4)  # type: _coconut.bool  #613 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #613 (line in Coconut source)
                if _coconut_case_match_check_4:  #613 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #613 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #613 (line in Coconut source)
                        if _coconut_match_temp_196:  #613 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports 1)")  #613 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #613 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #613 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_sentinel  #613 (line in Coconut source)
                        if not _coconut_match_temp_196:  #613 (line in Coconut source)
                            _coconut_match_temp_197 = _coconut.getattr(_Nest, '__match_args__', ())  # type: _coconut.typing.Any  #613 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_197, _coconut.tuple):  #613 (line in Coconut source)
                                raise _coconut.TypeError("_Nest.__match_args__ must be a tuple")  #613 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_197) < 2:  #613 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports %s)" % (_coconut.len(_coconut_match_temp_197),))  #613 (line in Coconut source)
                            _coconut_match_temp_198 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_197[0], _coconut_sentinel)  #613 (line in Coconut source)
                            _coconut_match_temp_199 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_197[1], _coconut_sentinel)  #613 (line in Coconut source)
                            if (_coconut_match_temp_198 is not _coconut_sentinel) and (_coconut_match_temp_199 is not _coconut_sentinel):  #613 (line in Coconut source)
                                _coconut_match_set_name_j = _coconut_match_temp_198  #613 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #613 (line in Coconut source)
                        if _coconut_case_match_check_4:  #613 (line in Coconut source)
                            if _coconut_match_set_name_j is not _coconut_sentinel:  #613 (line in Coconut source)
                                j = _coconut_match_set_name_j  #613 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #613 (line in Coconut source)
            return _coconut_tail_call(_fits, page, limit, ((cc, (item._replace(indent=i + j, doc=next_doc), rest)), others))  #614 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #615 (line in Coconut source)
        if TYPE_CHECKING:  #615 (line in Coconut source)
            x = _coconut_sentinel  #615 (line in Coconut source)
            y = _coconut_sentinel  #615 (line in Coconut source)
        _coconut_match_temp_200 = _Union  #615 (line in Coconut source)
        _coconut_match_temp_201 = _coconut.getattr(_coconut_match_temp_200, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_200, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_200)  #615 (line in Coconut source)
        _coconut_case_match_check_4 = True  #615 (line in Coconut source)
        if _coconut_case_match_check_4:  #615 (line in Coconut source)
            _coconut_case_match_check_4 = False  #615 (line in Coconut source)
            if not _coconut_case_match_check_4:  #615 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #615 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #615 (line in Coconut source)
                if (_coconut_match_temp_201) and (_coconut.isinstance(_coconut_case_match_to_4, _Union)):  #615 (line in Coconut source)
                    if TYPE_CHECKING:  #615 (line in Coconut source)
                        _coconut_match_temp_202 = _coconut_case_match_to_4  #615 (line in Coconut source)
                    else:  #615 (line in Coconut source)
                        _coconut_match_temp_202 = _coconut_tuple_getitem(_coconut_case_match_to_4, _coconut_all_fields)  #615 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_202) >= 2:  #615 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_202[0]  #615 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_202[1]  #615 (line in Coconut source)
                        _coconut_match_temp_203 = (_coconut.len(_coconut_match_temp_202) <= 2 if _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) <= 2 else _coconut.len(_coconut_match_temp_202) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_match_temp_202[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_match_temp_202) == 2  #615 (line in Coconut source)
                        if _coconut_match_temp_203:  #615 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #615 (line in Coconut source)
                if _coconut_case_match_check_4:  #615 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #615 (line in Coconut source)
                        x = _coconut_match_set_name_x  #615 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #615 (line in Coconut source)
                        y = _coconut_match_set_name_y  #615 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #615 (line in Coconut source)
                if (not _coconut_match_temp_201) and (_coconut.isinstance(_coconut_case_match_to_4, _Union)):  #615 (line in Coconut source)
                    _coconut_match_temp_204 = _coconut_self_match(_Union, _coconut_case_match_to_4)  # type: _coconut.bool  #615 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #615 (line in Coconut source)
                if _coconut_case_match_check_4:  #615 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #615 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #615 (line in Coconut source)
                        if _coconut_match_temp_204:  #615 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Union' only supports 1)")  #615 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #615 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #615 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #615 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #615 (line in Coconut source)
                        if not _coconut_match_temp_204:  #615 (line in Coconut source)
                            _coconut_match_temp_205 = _coconut.getattr(_Union, '__match_args__', ())  # type: _coconut.typing.Any  #615 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_205, _coconut.tuple):  #615 (line in Coconut source)
                                raise _coconut.TypeError("_Union.__match_args__ must be a tuple")  #615 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_205) < 2:  #615 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Union' only supports %s)" % (_coconut.len(_coconut_match_temp_205),))  #615 (line in Coconut source)
                            _coconut_match_temp_206 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_205[0], _coconut_sentinel)  #615 (line in Coconut source)
                            _coconut_match_temp_207 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_205[1], _coconut_sentinel)  #615 (line in Coconut source)
                            if (_coconut_match_temp_206 is not _coconut_sentinel) and (_coconut_match_temp_207 is not _coconut_sentinel):  #615 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_206  #615 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_207  #615 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #615 (line in Coconut source)
                        if _coconut_case_match_check_4:  #615 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #615 (line in Coconut source)
                                x = _coconut_match_set_name_x  #615 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #615 (line in Coconut source)
                                y = _coconut_match_set_name_y  #615 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #615 (line in Coconut source)
            return _coconut_tail_call(_fits, page, limit, ((cc, (item._replace(flat=True, doc=x), rest)), others if flat else ((cc, _push(item, y, rest)), others)))  #616 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #624 (line in Coconut source)
        _coconut_case_match_check_4 = True  #624 (line in Coconut source)
        if _coconut_case_match_check_4 and not (next_doc is not None):  #624 (line in Coconut source)
            _coconut_case_match_check_4 = False  #624 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #624 (line in Coconut source)
            if TYPE_CHECKING:  #624 (line in Coconut source)
                assert next_doc is not None  #624 (line in Coconut source)
            return _coconut_tail_call(_fits, page, limit, ((cc, _push(item, next_doc, rest)), others))  #625 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #626 (line in Coconut source)
        return _coconut_tail_call(_fits, page, limit, ((cc, rest), others))  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits_item)  #601 (line in Coconut source)


def _fix_trailing(out: T.Any) -> SimpleDocStream:  #630 (line in Coconut source)
# out as a tuple in order, dropping the indentation of empty lines
    _coconut_where_elems_0 = ((tuple)((map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, (iterate)(_coconut.operator.itemgetter((1)), out)))))[::-1]  #636 (line in Coconut source)


    return tuple((SLine(0) if (isinstance)(x, SLine) and (after is None or (isinstance)(after, SLine)) else x for x, after in zip(_coconut_where_elems_0, _coconut_where_elems_0[1:] + (None,))))  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fix_trailing)  #630 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def layoutPretty(options: LayoutOptions, doc: T.Any) -> SimpleDocStream:  #639 (line in Coconut source)
    """
    layoutPretty :: LayoutOptions -> Doc ann -> SimpleDocStream ann
    -- a group goes on one line if it, and the rest of the line after it,
    --  fits in the page width (and the ribbon: lineLength * ribbonFraction
    --  non-indentation characters)
    """  #645 (line in Coconut source)
    return _coconut_tail_call(_layout, options.layoutPageWidth, _doc(doc))  #646 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutPretty)  #639 (line in Coconut source)


layoutSmart = layoutPretty  #649 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def layoutCompact(doc: T.Any) -> SimpleDocStream:  #652 (line in Coconut source)
    """
    layoutCompact :: Doc ann -> SimpleDocStream ann
    -- every group broken and no indentation: fast, for output read by programs
    """  #656 (line in Coconut source)
    return _coconut_tail_call(_layout, None, _doc(doc))  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutCompact)  #652 (line in Coconut source)


def _render(x: SimpleDoc) -> str:  #660 (line in Coconut source)
    _coconut_case_match_to_5 = x  #661 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #662 (line in Coconut source)
    if TYPE_CHECKING:  #662 (line in Coconut source)
        t = _coconut_sentinel  #662 (line in Coconut source)
    _coconut_match_temp_208 = SText  #662 (line in Coconut source)
    _coconut_match_temp_209 = _coconut.getattr(_coconut_match_temp_208, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_208, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_208)  #662 (line in Coconut source)
    _coconut_case_match_check_5 = True  #662 (line in Coconut source)
    if _coconut_case_match_check_5:  #662 (line in Coconut source)
        _coconut_case_match_check_5 = False  #662 (line in Coconut source)
        if not _coconut_case_match_check_5:  #662 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #662 (line in Coconut source)
            if (_coconut_match_temp_209) and (_coconut.isinstance(_coconut_case_match_to_5, SText)):  #662 (line in Coconut source)
                if TYPE_CHECKING:  #662 (line in Coconut source)
                    _coconut_match_temp_210 = _coconut_case_match_to_5  #662 (line in Coconut source)
                else:  #662 (line in Coconut source)
                    _coconut_match_temp_210 = _coconut_tuple_getitem(_coconut_case_match_to_5, _coconut_all_fields)  #662 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_210) >= 1:  #662 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_210[0]  #662 (line in Coconut source)
                    _coconut_match_temp_211 = (_coconut.len(_coconut_match_temp_210) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_210) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {}) and _coconut_match_temp_210[i] == _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_5, "__match_args__") else _coconut.len(_coconut_match_temp_210) == 1  #662 (line in Coconut source)
                    if _coconut_match_temp_211:  #662 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #662 (line in Coconut source)
            if _coconut_case_match_check_5:  #662 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #662 (line in Coconut source)
                    t = _coconut_match_set_name_t  #662 (line in Coconut source)

        if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #662 (line in Coconut source)
            if (not _coconut_match_temp_209) and (_coconut.isinstance(_coconut_case_match_to_5, SText)):  #662 (line in Coconut source)
                _coconut_match_temp_212 = _coconut_self_match(SText, _coconut_case_match_to_5)  # type: _coconut.bool  #662 (line in Coconut source)
                _coconut_case_match_check_5 = True  #662 (line in Coconut source)
            if _coconut_case_match_check_5:  #662 (line in Coconut source)
                _coconut_case_match_check_5 = False  #662 (line in Coconut source)
                if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #662 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #662 (line in Coconut source)
                    if _coconut_match_temp_212:  #662 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_case_match_to_5  #662 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #662 (line in Coconut source)
                    if _coconut_case_match_check_5:  #662 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #662 (line in Coconut source)
                            t = _coconut_match_set_name_t  #662 (line in Coconut source)

                if not _coconut_case_match_check_5:  #662 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #662 (line in Coconut source)
                    if not _coconut_match_temp_212:  #662 (line in Coconut source)
                        _coconut_match_temp_213 = _coconut.getattr(SText, '__match_args__', ())  # type: _coconut.typing.Any  #662 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_213, _coconut.tuple):  #662 (line in Coconut source)
                            raise _coconut.TypeError("SText.__match_args__ must be a tuple")  #662 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_213) < 1:  #662 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'SText' only supports %s)" % (_coconut.len(_coconut_match_temp_213),))  #662 (line in Coconut source)
                        _coconut_match_temp_214 = _coconut.getattr(_coconut_case_match_to_5, _coconut_match_temp_213[0], _coconut_sentinel)  #662 (line in Coconut source)
                        if _coconut_match_temp_214 is not _coconut_sentinel:  #662 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_214  #662 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #662 (line in Coconut source)
                    if _coconut_case_match_check_5:  #662 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #662 (line in Coconut source)
                            t = _coconut_match_set_name_t  #662 (line in Coconut source)




    if _coconut_case_match_check_5 is True:  #662 (line in Coconut source)
        return t  #663 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #664 (line in Coconut source)
        if TYPE_CHECKING:  #664 (line in Coconut source)
            i = _coconut_sentinel  #664 (line in Coconut source)
        _coconut_match_temp_215 = SLine  #664 (line in Coconut source)
        _coconut_match_temp_216 = _coconut.getattr(_coconut_match_temp_215, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_215, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_215)  #664 (line in Coconut source)
        _coconut_case_match_check_5 = True  #664 (line in Coconut source)
        if _coconut_case_match_check_5:  #664 (line in Coconut source)
            _coconut_case_match_check_5 = False  #664 (line in Coconut source)
            if not _coconut_case_match_check_5:  #664 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #664 (line in Coconut source)
                if (_coconut_match_temp_216) and (_coconut.isinstance(_coconut_case_match_to_5, SLine)):  #664 (line in Coconut source)
                    if TYPE_CHECKING:  #664 (line in Coconut source)
                        _coconut_match_temp_217 = _coconut_case_match_to_5  #664 (line in Coconut source)
                    else:  #664 (line in Coconut source)
                        _coconut_match_temp_217 = _coconut_tuple_getitem(_coconut_case_match_to_5, _coconut_all_fields)  #664 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_217) >= 1:  #664 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_217[0]  #664 (line in Coconut source)
                        _coconut_match_temp_218 = (_coconut.len(_coconut_match_temp_217) <= 1 if _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_217) <= _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {}) and _coconut_match_temp_217[i] == _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__"))))) if _coconut.hasattr(_coconut_case_match_to_5, "__match_args__") else _coconut.len(_coconut_match_temp_217) == 1  #664 (line in Coconut source)
                        if _coconut_match_temp_218:  #664 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #664 (line in Coconut source)
                if _coconut_case_match_check_5:  #664 (line in Coconut source)
                    if _coconut_match_set_name_i is not _coconut_sentinel:  #664 (line in Coconut source)
                        i = _coconut_match_set_name_i  #664 (line in Coconut source)

            if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #664 (line in Coconut source)
                if (not _coconut_match_temp_216) and (_coconut.isinstance(_coconut_case_match_to_5, SLine)):  #664 (line in Coconut source)
                    _coconut_match_temp_219 = _coconut_self_match(SLine, _coconut_case_match_to_5)  # type: _coconut.bool  #664 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #664 (line in Coconut source)
                if _coconut_case_match_check_5:  #664 (line in Coconut source)
                    _coconut_case_match_check_5 = False  #664 (line in Coconut source)
                    if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #664 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_sentinel  #664 (line in Coconut source)
                        if _coconut_match_temp_219:  #664 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_case_match_to_5  #664 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #664 (line in Coconut source)
                        if _coconut_case_match_check_5:  #664 (line in Coconut source)
                            if _coconut_match_set_name_i is not _coconut_sentinel:  #664 (line in Coconut source)
                                i = _coconut_match_set_name_i  #664 (line in Coconut source)

                    if not _coconut_case_match_check_5:  #664 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_sentinel  #664 (line in Coconut source)
                        if not _coconut_match_temp_219:  #664 (line in Coconut source)
                            _coconut_match_temp_220 = _coconut.getattr(SLine, '__match_args__', ())  # type: _coconut.typing.Any  #664 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_220, _coconut.tuple):  #664 (line in Coconut source)
                                raise _coconut.TypeError("SLine.__match_args__ must be a tuple")  #664 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_220) < 1:  #664 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'SLine' only supports %s)" % (_coconut.len(_coconut_match_temp_220),))  #664 (line in Coconut source)
                            _coconut_match_temp_221 = _coconut.getattr(_coconut_case_match_to_5, _coconut_match_temp_220[0], _coconut_sentinel)  #664 (line in Coconut source)
                            if _coconut_match_temp_221 is not _coconut_sentinel:  #664 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut_match_temp_221  #664 (line in Coconut source)
                                _coconut_case_match_check_5 = True  #664 (line in Coconut source)
                        if _coconut_case_match_check_5:  #664 (line in Coconut source)
                            if _coconut_match_set_name_i is not _coconut_sentinel:  #664 (line in Coconut source)
                                i = _coconut_match_set_name_i  #664 (line in Coconut source)




        if _coconut_case_match_check_5 is True:  #664 (line in Coconut source)
            return "\n" + " " * i  #665 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #666 (line in Coconut source)
        return ""  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #660 (line in Coconut source)


@_coconut_tco  #670 (line in Coconut source)
def renderString(stream: SimpleDocStream) -> str:  #670 (line in Coconut source)
    """
    renderString :: SimpleDocStream ann -> String
    -- (Prettyprinter.Render.String) annotations are dropped
    """  #674 (line in Coconut source)
    return _coconut_tail_call(("".join), (map)(_render, stream))  #675 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderString)  #670 (line in Coconut source)


renderStrict = renderString  #682 (line in Coconut source)


@_coconut_tco  #685 (line in Coconut source)
def putDoc(doc: T.Any) -> IO:  #685 (line in Coconut source)
    """
    putDoc :: Doc AnsiStyle -> IO ()
    -- (Prettyprinter.Util) print doc with the default options
    """  #689 (line in Coconut source)
    return _coconut_tail_call(putStr, str(_doc(doc)))  #690 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putDoc)  #685 (line in Coconut source)


__all__ = ["Doc", "pretty", "viaShow", "unsafeViaShow", "emptyDoc", "hardline", "line", "line_", "softline", "softline_", "group", "flatAlt", "nest", "column", "nesting", "pageWidth", "align", "hang", "indent", "spaces", "width", "fill", "fillBreak", "_coconut_op_U3c_U2b_U3e", "concatWith", "hsep", "vsep", "fillSep", "sep", "hcat", "vcat", "fillCat", "cat", "punctuate", "enclose", "surround", "encloseSep", "list", "tupled", "plural", "squotes", "dquotes", "parens", "angles", "brackets", "braces", "lparen", "rparen", "langle", "rangle", "lbracket", "rbracket", "lbrace", "rbrace", "squote", "dquote", "semi", "colon", "comma", "space", "dot", "slash", "backslash", "equals", "pipe", "annotate", "alterAnnotations", "unAnnotate", "reAnnotate", "PageWidth", "AvailablePerLine", "Unbounded", "LayoutOptions", "defaultLayoutOptions", "SimpleDoc", "SimpleDocStream", "SText", "SLine", "SAnnPush", "SAnnPop", "layoutPretty", "layoutSmart", "layoutCompact", "renderString", "renderStrict", "putDoc"]  #693 (line in Coconut source)
