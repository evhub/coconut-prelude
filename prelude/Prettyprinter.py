#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2085982e

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from Prettyprinter.coco by the Coconut compiler; edit that file rather than this one.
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
show(doc). Docs combine with mappend (<>) or with the (<+>) operator,
which puts a space between them, and strings combine with docs as if
they were pretty(string), as with OverloadedStrings. pretty(x) uses the
__pretty__ method if x has one.

The layout engine is an interpreter over an explicit stack, so documents
of any depth lay out without recursion. group is a node evaluated in flat
or break mode (as in Wadler's paper) rather than an eagerly flattened
copy, which gives the same layouts.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev3', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
_coconut_pop_path = False
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    if _coconut_cached__coconut__ is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_cached__coconut__
        del _coconut_sys.modules['__coconut__']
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_reiterable, _coconut_self_match_types, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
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
    def __mappend__(self, other: T.Any) -> Doc:  #62 (line in Coconut source)
        return _coconut_tail_call(_Cat, _this(self), _doc(other))  #62 (line in Coconut source)



    @staticmethod  #64 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def __mempty__() -> Doc:  #65 (line in Coconut source)
        return _coconut_tail_call(_Empty)  #65 (line in Coconut source)

# (no __add__: the cases' generated __add__ would shadow it)


    @_coconut_tco  #68 (line in Coconut source)
    def __radd__(self, other: T.Any) -> Doc:  #68 (line in Coconut source)
        return _coconut_tail_call(_Cat, _doc(other), _this(self))  #68 (line in Coconut source)



    @_coconut_tco  #70 (line in Coconut source)
    def __fmap__(self, func: T.Callable[[T.Any,], T.Any]) -> Doc:  #70 (line in Coconut source)
        return _coconut_tail_call(reAnnotate, func, _this(self))  #70 (line in Coconut source)



    @_coconut_tco  #72 (line in Coconut source)
    def __str__(self) -> str:  #72 (line in Coconut source)
        return _coconut_tail_call(renderString, layoutPretty(defaultLayoutOptions, _this(self)))  #72 (line in Coconut source)



    @_coconut_tco  #74 (line in Coconut source)
    def __show__(self) -> str:  #74 (line in Coconut source)
        return _coconut_tail_call(str, self)  #74 (line in Coconut source)



_coconut_case_data_Doc.__name__ = _coconut_case_data_Doc.__qualname__ = _coconut_py_str('Doc')  #44 (line in Coconut source)
class _Fail(_coconut.collections.namedtuple("_Fail", ()), _coconut_case_data_Doc, _coconut.case_data_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)

class _Empty(_coconut.collections.namedtuple("_Empty", ()), _coconut_case_data_Doc, _coconut.case_data_variant):  #49 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ()  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #49 (line in Coconut source)

class _Text(_coconut.typing.NamedTuple("_Text", [("text", 'str')]), _coconut_case_data_Doc, _coconut.case_data_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('text',)  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #50 (line in Coconut source)

class _Line(_coconut.collections.namedtuple("_Line", ()), _coconut_case_data_Doc, _coconut.case_data_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #51 (line in Coconut source)

class _FlatAlt(_coconut.typing.NamedTuple("_FlatAlt", [("default", 'T.Any'), ("flat", 'T.Any')]), _coconut_case_data_Doc, _coconut.case_data_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ('default', 'flat')  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)

class _Cat(_coconut.typing.NamedTuple("_Cat", [("left", 'T.Any'), ("right", 'T.Any')]), _coconut_case_data_Doc, _coconut.case_data_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('left', 'right')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)

class _Nest(_coconut.typing.NamedTuple("_Nest", [("indent", 'int'), ("doc", 'T.Any')]), _coconut_case_data_Doc, _coconut.case_data_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('indent', 'doc')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #54 (line in Coconut source)

class _Union(_coconut.typing.NamedTuple("_Union", [("flat", 'T.Any'), ("broken", 'T.Any')]), _coconut_case_data_Doc, _coconut.case_data_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('flat', 'broken')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #55 (line in Coconut source)

class _Column(_coconut.typing.NamedTuple("_Column", [("func", 'T.Callable[[int,], T.Any]')]), _coconut_case_data_Doc, _coconut.case_data_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('func',)  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)

class _Nesting(_coconut.typing.NamedTuple("_Nesting", [("func", 'T.Callable[[int,], T.Any]')]), _coconut_case_data_Doc, _coconut.case_data_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('func',)  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #57 (line in Coconut source)

class _WithPageWidth(_coconut.typing.NamedTuple("_WithPageWidth", [("func", 'T.Callable[[T.Any,], T.Any]')]), _coconut_case_data_Doc, _coconut.case_data_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('func',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #58 (line in Coconut source)

class _Annotated(_coconut.typing.NamedTuple("_Annotated", [("ann", 'T.Any'), ("doc", 'T.Any')]), _coconut_case_data_Doc, _coconut.case_data_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('ann', 'doc')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)

class _Alter(_coconut.typing.NamedTuple("_Alter", [("func", 'T.Callable[[T.Any,], T.Sequence[T.Any]]'), ("doc", 'T.Any')]), _coconut_case_data_Doc, _coconut.case_data_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('func', 'doc')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    Doc = _Fail | _Empty | _Text | _Line | _FlatAlt | _Cat | _Nest | _Union | _Column | _Nesting | _WithPageWidth | _Annotated | _Alter  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    Doc = _coconut_case_data_Doc  #44 (line in Coconut source)

def _this(doc: T.Any) -> Doc:  #77 (line in Coconut source)
    return doc  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_this)  #79 (line in Coconut source)

def _doc(x: T.Any) -> Doc:  #80 (line in Coconut source)
    return x if (isinstance)(x, Doc) else pretty(x)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_doc)  #82 (line in Coconut source)

@_coconut_tco  #83 (line in Coconut source)
def _cat(*docs: T.Any) -> Doc:  #83 (line in Coconut source)
    return _coconut_tail_call((reduce), _Cat, (map)(_doc, docs))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cat)  #89 (line in Coconut source)

def _text(s: str) -> Doc:  #90 (line in Coconut source)
    return _Text(s) if s else _Empty()  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #92 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def pretty(x: T.Any) -> Doc:  #93 (line in Coconut source)
    """
    pretty :: Pretty a => a -> Doc ann
    -- strs (split into lines), numbers, bools, None as (), lists (with
    --  list), tuples (with tupled), Maybe (Nothing is emptyDoc), and Docs;
    --  overridden by the __pretty__ method
    """  #99 (line in Coconut source)
    if (hasattr)(x, "__pretty__"):  #100 (line in Coconut source)
        return _coconut_tail_call(x.__pretty__)  #101 (line in Coconut source)
    if (isinstance)(x, Doc):  #102 (line in Coconut source)
        return x  #103 (line in Coconut source)
    _coconut_case_match_to_0 = x  #104 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #105 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, str):  #105 (line in Coconut source)
        _coconut_case_match_check_0 = True  #105 (line in Coconut source)
    if _coconut_case_match_check_0:  #105 (line in Coconut source)
        _coconut_case_match_check_0 = False  #105 (line in Coconut source)
        if not _coconut_case_match_check_0:  #105 (line in Coconut source)
            if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #105 (line in Coconut source)
                _coconut_case_match_check_0 = True  #105 (line in Coconut source)

        if not _coconut_case_match_check_0:  #105 (line in Coconut source)
            if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #105 (line in Coconut source)
                _coconut_match_temp_0 = _coconut.getattr(str, '__match_args__', ())  # type: _coconut.typing.Any  #105 (line in Coconut source)
                if not _coconut.isinstance(_coconut_match_temp_0, _coconut.tuple):  #105 (line in Coconut source)
                    raise _coconut.TypeError("str.__match_args__ must be a tuple")  #105 (line in Coconut source)
                if _coconut.len(_coconut_match_temp_0) < 0:  #105 (line in Coconut source)
                    raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'str' only supports %s)" % (_coconut.len(_coconut_match_temp_0),))  #105 (line in Coconut source)
                _coconut_case_match_check_0 = True  #105 (line in Coconut source)


    if _coconut_case_match_check_0 is True:  #105 (line in Coconut source)
        return _coconut_tail_call((vsep), (map)(_text, x.split("\n")))  #106 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #111 (line in Coconut source)
        _coconut_case_match_check_0 = True  #111 (line in Coconut source)
        if _coconut_case_match_check_0:  #111 (line in Coconut source)
            _coconut_case_match_check_0 = False  #111 (line in Coconut source)
            if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, bool):  #111 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #111 (line in Coconut source)
                if _coconut_case_match_check_0:  #111 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #111 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #111 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #111 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #111 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut.getattr(bool, '__match_args__', ())  # type: _coconut.typing.Any  #111 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple):  #111 (line in Coconut source)
                                raise _coconut.TypeError("bool.__match_args__ must be a tuple")  #111 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_1) < 0:  #111 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'bool' only supports %s)" % (_coconut.len(_coconut_match_temp_1),))  #111 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #111 (line in Coconut source)



            if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, int):  #111 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #111 (line in Coconut source)
                if _coconut_case_match_check_0:  #111 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #111 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #111 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #111 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #111 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut.getattr(int, '__match_args__', ())  # type: _coconut.typing.Any  #111 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_2, _coconut.tuple):  #111 (line in Coconut source)
                                raise _coconut.TypeError("int.__match_args__ must be a tuple")  #111 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_2) < 0:  #111 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'int' only supports %s)" % (_coconut.len(_coconut_match_temp_2),))  #111 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #111 (line in Coconut source)



            if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, float):  #111 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #111 (line in Coconut source)
                if _coconut_case_match_check_0:  #111 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #111 (line in Coconut source)
                    if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #111 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #111 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #111 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #111 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut.getattr(float, '__match_args__', ())  # type: _coconut.typing.Any  #111 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple):  #111 (line in Coconut source)
                                raise _coconut.TypeError("float.__match_args__ must be a tuple")  #111 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_3) < 0:  #111 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'float' only supports %s)" % (_coconut.len(_coconut_match_temp_3),))  #111 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #111 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #111 (line in Coconut source)
            return _coconut_tail_call(_Text, show(x))  #112 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #113 (line in Coconut source)
        if _coconut_case_match_to_0 is None:  #113 (line in Coconut source)
            _coconut_case_match_check_0 = True  #113 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #113 (line in Coconut source)
            return _coconut_tail_call(_Text, "()")  #114 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #115 (line in Coconut source)
        if TYPE_CHECKING:  #115 (line in Coconut source)
            y = _coconut_sentinel  #115 (line in Coconut source)
        _coconut_match_temp_5 = Just  #115 (line in Coconut source)
        _coconut_match_temp_4 = _coconut.getattr(_coconut_match_temp_5, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_5)  #115 (line in Coconut source)
        _coconut_case_match_check_0 = True  #115 (line in Coconut source)
        if _coconut_case_match_check_0:  #115 (line in Coconut source)
            _coconut_case_match_check_0 = False  #115 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #115 (line in Coconut source)
                if (_coconut_match_temp_4) and (_coconut.isinstance(_coconut_case_match_to_0, Just)) and (_coconut.len(_coconut_case_match_to_0) >= 1):  #115 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_case_match_to_0[0]  #115 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 1  #115 (line in Coconut source)
                    if _coconut_match_temp_6:  #115 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #115 (line in Coconut source)
                if _coconut_case_match_check_0:  #115 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #115 (line in Coconut source)
                        y = _coconut_match_set_name_y  #115 (line in Coconut source)

            if not _coconut_case_match_check_0:  #115 (line in Coconut source)
                if (not _coconut_match_temp_4) and (_coconut.isinstance(_coconut_case_match_to_0, Just)):  #115 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #115 (line in Coconut source)
                if _coconut_case_match_check_0:  #115 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #115 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #115 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #115 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #115 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_case_match_to_0  #115 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #115 (line in Coconut source)
                        if _coconut_case_match_check_0:  #115 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #115 (line in Coconut source)
                                y = _coconut_match_set_name_y  #115 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #115 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #115 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #115 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #115 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_7, _coconut.tuple):  #115 (line in Coconut source)
                                raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #115 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_7) < 1:  #115 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_7),))  #115 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut.getattr(_coconut_case_match_to_0, _coconut_match_temp_7[0], _coconut_sentinel)  #115 (line in Coconut source)
                            if _coconut_match_temp_8 is not _coconut_sentinel:  #115 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_8  #115 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #115 (line in Coconut source)
                        if _coconut_case_match_check_0:  #115 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #115 (line in Coconut source)
                                y = _coconut_match_set_name_y  #115 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #115 (line in Coconut source)
            return _coconut_tail_call(pretty, y)  #116 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #117 (line in Coconut source)
        _coconut_case_match_check_0 = True  #117 (line in Coconut source)
        if _coconut_case_match_check_0 and not (x == nothing):  #117 (line in Coconut source)
            _coconut_case_match_check_0 = False  #117 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #117 (line in Coconut source)
            return _coconut_tail_call(_Empty)  #118 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #119 (line in Coconut source)
        _coconut_case_match_check_0 = True  #119 (line in Coconut source)
        if _coconut_case_match_check_0 and not (_is_plain_tuple(x)):  #119 (line in Coconut source)
            _coconut_case_match_check_0 = False  #119 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #119 (line in Coconut source)
            return _coconut_tail_call((tupled), (map)(pretty, x))  #120 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #125 (line in Coconut source)
        _coconut_match_temp_10 = _builtins.list  #125 (line in Coconut source)
        _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_10, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_10)  #125 (line in Coconut source)
        _coconut_case_match_check_0 = True  #125 (line in Coconut source)
        if _coconut_case_match_check_0:  #125 (line in Coconut source)
            _coconut_case_match_check_0 = False  #125 (line in Coconut source)
            if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #125 (line in Coconut source)
                if (_coconut_match_temp_9) and (_coconut.isinstance(_coconut_case_match_to_0, _builtins.list)):  #125 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut.len(_coconut_case_match_to_0) <= _coconut.max(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {}) and _coconut_case_match_to_0[i] == _coconut.getattr(_coconut_case_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_0, "__match_args__") else _coconut.len(_coconut_case_match_to_0) == 0  #125 (line in Coconut source)
                    if _coconut_match_temp_11:  #125 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #125 (line in Coconut source)

            if not _coconut_case_match_check_0:  #125 (line in Coconut source)
                if (not _coconut_match_temp_9) and (_coconut.isinstance(_coconut_case_match_to_0, _builtins.list)):  #125 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #125 (line in Coconut source)
                if _coconut_case_match_check_0:  #125 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #125 (line in Coconut source)
                    if not _coconut_case_match_check_0 and not TYPE_CHECKING:  #125 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #125 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #125 (line in Coconut source)

                    if not _coconut_case_match_check_0:  #125 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_0) in _coconut_self_match_types:  #125 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut.getattr(_builtins.list, '__match_args__', ())  # type: _coconut.typing.Any  #125 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_12, _coconut.tuple):  #125 (line in Coconut source)
                                raise _coconut.TypeError("_builtins.list.__match_args__ must be a tuple")  #125 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_12) < 0:  #125 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_builtins.list' only supports %s)" % (_coconut.len(_coconut_match_temp_12),))  #125 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #125 (line in Coconut source)




        if _coconut_case_match_check_0 is True:  #125 (line in Coconut source)
            return _coconut_tail_call((align), (list)((map)(pretty, x)))  #126 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
        _coconut_case_match_check_0 = True  #132 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
            raise TypeError("no Pretty instance for {_coconut_format_0}".format(_coconut_format_0=(type(x).__name__)))  #133 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #104 (line in Coconut source)
        if TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut.match_already_handled()  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pretty)  #135 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def viaShow(x: T.Any) -> Doc:  #136 (line in Coconut source)
    """
    viaShow :: Show a => a -> Doc ann
    """  #139 (line in Coconut source)
    return _coconut_tail_call(pretty, show(x))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viaShow)  #142 (line in Coconut source)

unsafeViaShow = viaShow  #143 (line in Coconut source)

#: emptyDoc :: Doc ann
emptyDoc: Doc = _Empty()  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)

#: hardline :: Doc ann
#: -- a line break that is never flattened
hardline: Doc = _Line()  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)

#: line :: Doc ann
#: -- a line break, or a space when flattened
line: Doc = _FlatAlt(_Line(), _Text(" "))  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)

#: line' :: Doc ann
#: -- a line break, or nothing when flattened
line_: Doc = _FlatAlt(_Line(), _Empty())  #158 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #158 (line in Coconut source)

#: softline :: Doc ann
#: -- a space if the rest fits on the line, else a line break
softline: Doc = _Union(_Text(" "), _Line())  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #162 (line in Coconut source)

#: softline' :: Doc ann
softline_: Doc = _Union(_Empty(), _Line())  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def group(doc: T.Any) -> Doc:  #168 (line in Coconut source)
    """
    group :: Doc ann -> Doc ann
    -- doc on one line (flattened) if it fits, else doc as is
    """  #172 (line in Coconut source)
    return _coconut_tail_call(_Union, _doc(doc), _doc(doc))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #175 (line in Coconut source)

@_coconut_tco  #176 (line in Coconut source)
def flatAlt(default: T.Any, flat: T.Any) -> Doc:  #176 (line in Coconut source)
    """
    flatAlt :: Doc ann -> Doc ann -> Doc ann
    -- default, or flat when flattened by group
    """  #180 (line in Coconut source)
    return _coconut_tail_call(_FlatAlt, _doc(default), _doc(flat))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatAlt)  #183 (line in Coconut source)

def nest(i: int, doc: T.Any) -> Doc:  #184 (line in Coconut source)
    """
    nest :: Int -> Doc ann -> Doc ann
    -- doc with its line breaks indented by i more
    """  #188 (line in Coconut source)
    return _doc(doc) if i == 0 else _Nest(i, _doc(doc))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nest)  #191 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def column(func: T.Callable[[int,], T.Any]) -> Doc:  #192 (line in Coconut source)
    """
    column :: (Int -> Doc ann) -> Doc ann
    -- the doc for the current column
    """  #196 (line in Coconut source)
    return _coconut_tail_call(_Column, _coconut_base_compose(func, (_doc, 0, False)))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(column)  #199 (line in Coconut source)

@_coconut_tco  #200 (line in Coconut source)
def nesting(func: T.Callable[[int,], T.Any]) -> Doc:  #200 (line in Coconut source)
    """
    nesting :: (Int -> Doc ann) -> Doc ann
    -- the doc for the current nesting level
    """  #204 (line in Coconut source)
    return _coconut_tail_call(_Nesting, _coconut_base_compose(func, (_doc, 0, False)))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nesting)  #207 (line in Coconut source)

@_coconut_tco  #208 (line in Coconut source)
def pageWidth(func: T.Callable[[T.Any,], T.Any]) -> Doc:  #208 (line in Coconut source)
    """
    pageWidth :: (PageWidth -> Doc ann) -> Doc ann
    """  #211 (line in Coconut source)
    return _coconut_tail_call(_WithPageWidth, _coconut_base_compose(func, (_doc, 0, False)))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pageWidth)  #214 (line in Coconut source)

@_coconut_tco  #215 (line in Coconut source)
def align(doc: T.Any) -> Doc:  #215 (line in Coconut source)
    """
    align :: Doc ann -> Doc ann
    -- doc with its nesting level set to the current column
    """  #219 (line in Coconut source)
    return _coconut_tail_call(column, lambda k: nesting(lambda i: nest(k - i, doc)))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(align)  #222 (line in Coconut source)

@_coconut_tco  #223 (line in Coconut source)
def hang(i: int, doc: T.Any) -> Doc:  #223 (line in Coconut source)
    """
    hang :: Int -> Doc ann -> Doc ann
    -- doc aligned, with every line but the first indented by i
    """  #227 (line in Coconut source)
    return _coconut_tail_call(align, nest(i, doc))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hang)  #230 (line in Coconut source)

@_coconut_tco  #231 (line in Coconut source)
def indent(i: int, doc: T.Any) -> Doc:  #231 (line in Coconut source)
    """
    indent :: Int -> Doc ann -> Doc ann
    -- doc indented by i, starting at the current column
    """  #235 (line in Coconut source)
    return _coconut_tail_call(hang, i, _cat(spaces(i), doc))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indent)  #238 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def spaces(n: int) -> Doc:  #239 (line in Coconut source)
    """
    -- (the prettyprinter Util's spaces) n spaces
    """  #242 (line in Coconut source)
    return _coconut_tail_call(_text, " " * n)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spaces)  #245 (line in Coconut source)

@_coconut_tco  #246 (line in Coconut source)
def width(doc: T.Any, func: T.Callable[[int,], T.Any]) -> Doc:  #246 (line in Coconut source)
    """
    width :: Doc ann -> (Int -> Doc ann) -> Doc ann
    -- doc, followed by func of the width doc took up
    """  #250 (line in Coconut source)
    return _coconut_tail_call(column, lambda start: _cat(doc, column(lambda end: func(end - start))))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(width)  #253 (line in Coconut source)

@_coconut_tco  #254 (line in Coconut source)
def fill(n: int, doc: T.Any) -> Doc:  #254 (line in Coconut source)
    """
    fill :: Int -> Doc ann -> Doc ann
    -- doc, padded with spaces to width n
    """  #258 (line in Coconut source)
    return _coconut_tail_call(width, doc, lambda w: spaces(n - w))  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fill)  #261 (line in Coconut source)

@_coconut_tco  #262 (line in Coconut source)
def fillBreak(n: int, doc: T.Any) -> Doc:  #262 (line in Coconut source)
    """
    fillBreak :: Int -> Doc ann -> Doc ann
    -- like fill, but with a line break (to indentation n) when doc is wider
    """  #266 (line in Coconut source)
    return _coconut_tail_call(width, doc, lambda w: nest(n, line_) if w > n else spaces(n - w))  #267 (line in Coconut source)


# Combining docs:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillBreak)  #274 (line in Coconut source)

@_coconut_tco  #275 (line in Coconut source)
def _coconut_op_U3c_U2b_U3e(x, y):  #275 (line in Coconut source)
    """
    (<+>) :: Doc ann -> Doc ann -> Doc ann
    -- x and y with a space between them
    """  #279 (line in Coconut source)
    return _coconut_tail_call(_cat, x, " ", y)  #280 (line in Coconut source)



def concatWith(func: T.Callable[[Doc, Doc], Doc], docs: T.Iterable[T.Any]) -> Doc:  #283 (line in Coconut source)
    """
    concatWith :: Foldable t => (Doc ann -> Doc ann -> Doc ann) -> t (Doc ann) -> Doc ann
    """  #286 (line in Coconut source)
    _coconut_where_ds_0 = _builtins.list(map(_doc, docs))  #288 (line in Coconut source)


    return reduce(func, _coconut_where_ds_0) if _coconut_where_ds_0 else _Empty()  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatWith)  #286 (line in Coconut source)

@_coconut_tco  #287 (line in Coconut source)
def hsep(docs: T.Iterable[T.Any]) -> Doc:  #291 (line in Coconut source)
    """
    hsep :: [Doc ann] -> Doc ann
    -- docs separated by spaces
    """  #295 (line in Coconut source)
    return _coconut_tail_call(concatWith, (_coconut_op_U3c_U2b_U3e), docs)  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hsep)  #298 (line in Coconut source)

@_coconut_tco  #299 (line in Coconut source)
def vsep(docs: T.Iterable[T.Any]) -> Doc:  #299 (line in Coconut source)
    """
    vsep :: [Doc ann] -> Doc ann
    -- docs separated by lines (spaces when grouped)
    """  #303 (line in Coconut source)
    return _coconut_tail_call(concatWith, _coconut_complex_partial(_cat, {1: line}, 3, ()), docs)  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vsep)  #306 (line in Coconut source)

@_coconut_tco  #307 (line in Coconut source)
def fillSep(docs: T.Iterable[T.Any]) -> Doc:  #307 (line in Coconut source)
    """
    fillSep :: [Doc ann] -> Doc ann
    -- docs separated by softlines: as many on each line as fit
    """  #311 (line in Coconut source)
    return _coconut_tail_call(concatWith, _coconut_complex_partial(_cat, {1: softline}, 3, ()), docs)  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillSep)  #314 (line in Coconut source)

@_coconut_tco  #315 (line in Coconut source)
def sep(docs: T.Iterable[T.Any]) -> Doc:  #315 (line in Coconut source)
    """
    sep :: [Doc ann] -> Doc ann
    -- hsep if it fits, else vsep
    """  #319 (line in Coconut source)
    return _coconut_tail_call((group), vsep(docs))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sep)  #322 (line in Coconut source)

@_coconut_tco  #323 (line in Coconut source)
def hcat(docs: T.Iterable[T.Any]) -> Doc:  #323 (line in Coconut source)
    """
    hcat :: [Doc ann] -> Doc ann
    """  #326 (line in Coconut source)
    return _coconut_tail_call(concatWith, _Cat, docs)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hcat)  #329 (line in Coconut source)

@_coconut_tco  #330 (line in Coconut source)
def vcat(docs: T.Iterable[T.Any]) -> Doc:  #330 (line in Coconut source)
    """
    vcat :: [Doc ann] -> Doc ann
    -- docs separated by line's (nothing when grouped)
    """  #334 (line in Coconut source)
    return _coconut_tail_call(concatWith, _coconut_complex_partial(_cat, {1: line_}, 3, ()), docs)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vcat)  #337 (line in Coconut source)

@_coconut_tco  #338 (line in Coconut source)
def fillCat(docs: T.Iterable[T.Any]) -> Doc:  #338 (line in Coconut source)
    """
    fillCat :: [Doc ann] -> Doc ann
    """  #341 (line in Coconut source)
    return _coconut_tail_call(concatWith, _coconut_complex_partial(_cat, {1: softline_}, 3, ()), docs)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fillCat)  #344 (line in Coconut source)

@_coconut_tco  #345 (line in Coconut source)
def cat(docs: T.Iterable[T.Any]) -> Doc:  #345 (line in Coconut source)
    """
    cat :: [Doc ann] -> Doc ann
    -- hcat if it fits, else vcat
    """  #349 (line in Coconut source)
    return _coconut_tail_call((group), vcat(docs))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cat)  #352 (line in Coconut source)

def punctuate(p: T.Any, docs: T.Iterable[T.Any]) -> T.List[Doc]:  #353 (line in Coconut source)
    """
    punctuate :: Doc ann -> [Doc ann] -> [Doc ann]
    -- p appended to every doc but the last
    """  #357 (line in Coconut source)
    _coconut_where_ds_1 = _builtins.list(map(_doc, docs))  #359 (line in Coconut source)


    return [_cat(d, p) if i < len(_coconut_where_ds_1) - 1 else d for i, d in enumerate(_coconut_where_ds_1)]  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(punctuate)  #357 (line in Coconut source)

@_coconut_tco  #358 (line in Coconut source)
def enclose(l: T.Any, r: T.Any, doc: T.Any) -> Doc:  #362 (line in Coconut source)
    """
    enclose :: Doc ann -> Doc ann -> Doc ann -> Doc ann
    """  #365 (line in Coconut source)
    return _coconut_tail_call(_cat, l, doc, r)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enclose)  #368 (line in Coconut source)

@_coconut_tco  #369 (line in Coconut source)
def surround(doc: T.Any, l: T.Any, r: T.Any) -> Doc:  #369 (line in Coconut source)
    """
    surround :: Doc ann -> Doc ann -> Doc ann -> Doc ann
    """  #372 (line in Coconut source)
    return _coconut_tail_call(_cat, l, doc, r)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(surround)  #375 (line in Coconut source)

@_coconut_tco  #376 (line in Coconut source)
def encloseSep(l: T.Any, r: T.Any, s: T.Any, docs: T.Iterable[T.Any]) -> Doc:  #376 (line in Coconut source)
    """
    encloseSep :: Doc ann -> Doc ann -> Doc ann -> [Doc ann] -> Doc ann
    -- docs between l and r, with s before every doc but the first:
    --  "[1, 2, 3]" on one line, or with the separators lined up
    """  #381 (line in Coconut source)
    ds = _builtins.list(docs)  #382 (line in Coconut source)
    if len(ds) <= 1:  #383 (line in Coconut source)
        return _coconut_tail_call(_cat, l, hcat(ds), r)  #384 (line in Coconut source)
    return _coconut_tail_call(_cat, cat((_cat(sep_, d) for sep_, d in zip((l,) + (s,) * (len(ds) - 1), ds))), r)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encloseSep)  #387 (line in Coconut source)

@_coconut_tco  #388 (line in Coconut source)
def list(docs: T.Iterable[T.Any]) -> Doc:  #388 (line in Coconut source)
    """
    list :: [Doc ann] -> Doc ann
    -- [a, b, c] on one line, or one item per line with leading commas
    """  #392 (line in Coconut source)
    return _coconut_tail_call((group), encloseSep(flatAlt("[ ", "["), flatAlt(" ]", "]"), ", ", docs))  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(list)  #395 (line in Coconut source)

@_coconut_tco  #396 (line in Coconut source)
def tupled(docs: T.Iterable[T.Any]) -> Doc:  #396 (line in Coconut source)
    """
    tupled :: [Doc ann] -> Doc ann
    -- (a, b, c) on one line, or one item per line with leading commas
    """  #400 (line in Coconut source)
    return _coconut_tail_call((group), encloseSep(flatAlt("( ", "("), flatAlt(" )", ")"), ", ", docs))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tupled)  #403 (line in Coconut source)

def plural(one: T.Any, many: T.Any, n: int) -> T.Any:  #404 (line in Coconut source)
    """
    plural :: (Num amount, Eq amount) => doc -> doc -> amount -> doc
    """  #407 (line in Coconut source)
    return one if n == 1 else many  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plural)  #410 (line in Coconut source)

@_coconut_tco  #411 (line in Coconut source)
def squotes(doc: T.Any) -> Doc:  #411 (line in Coconut source)
    return _coconut_tail_call(enclose, "'", "'", doc)  #411 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(squotes)  #411 (line in Coconut source)

@_coconut_tco  #412 (line in Coconut source)
def dquotes(doc: T.Any) -> Doc:  #412 (line in Coconut source)
    return _coconut_tail_call(enclose, '"', '"', doc)  #412 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dquotes)  #412 (line in Coconut source)

@_coconut_tco  #413 (line in Coconut source)
def parens(doc: T.Any) -> Doc:  #413 (line in Coconut source)
    return _coconut_tail_call(enclose, "(", ")", doc)  #413 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parens)  #413 (line in Coconut source)

@_coconut_tco  #414 (line in Coconut source)
def angles(doc: T.Any) -> Doc:  #414 (line in Coconut source)
    return _coconut_tail_call(enclose, "<", ">", doc)  #414 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(angles)  #414 (line in Coconut source)

@_coconut_tco  #415 (line in Coconut source)
def brackets(doc: T.Any) -> Doc:  #415 (line in Coconut source)
    return _coconut_tail_call(enclose, "[", "]", doc)  #415 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(brackets)  #415 (line in Coconut source)

@_coconut_tco  #416 (line in Coconut source)
def braces(doc: T.Any) -> Doc:  #416 (line in Coconut source)
    return _coconut_tail_call(enclose, "{", "}", doc)  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(braces)  #418 (line in Coconut source)

lparen, rparen, langle, rangle, lbracket, rbracket, lbrace, rbrace = map(_Text, "()<>[]{}")  #419 (line in Coconut source)
squote, dquote, semi, colon, comma, space, dot, slash, backslash, equals, pipe = map(_Text, "'\";:, ./\\=|")  #420 (line in Coconut source)


# Annotations:


@_coconut_tco  #426 (line in Coconut source)
def annotate(ann: T.Any, doc: T.Any) -> Doc:  #426 (line in Coconut source)
    """
    annotate :: ann -> Doc ann -> Doc ann
    """  #429 (line in Coconut source)
    return _coconut_tail_call(_Annotated, ann, _doc(doc))  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotate)  #432 (line in Coconut source)

@_coconut_tco  #433 (line in Coconut source)
def alterAnnotations(func: T.Callable[[T.Any,], T.Sequence[T.Any]], doc: T.Any) -> Doc:  #433 (line in Coconut source)
    """
    alterAnnotations :: (ann -> [ann']) -> Doc ann -> Doc ann'
    """  #436 (line in Coconut source)
    return _coconut_tail_call(_Alter, func, _doc(doc))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterAnnotations)  #439 (line in Coconut source)

@_coconut_tco  #440 (line in Coconut source)
def unAnnotate(doc: T.Any) -> Doc:  #440 (line in Coconut source)
    """
    unAnnotate :: Doc ann -> Doc xxx
    """  #443 (line in Coconut source)
    return _coconut_tail_call(alterAnnotations, const(()), doc)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unAnnotate)  #446 (line in Coconut source)

@_coconut_tco  #447 (line in Coconut source)
def reAnnotate(func: T.Callable[[T.Any,], T.Any], doc: T.Any) -> Doc:  #447 (line in Coconut source)
    """
    reAnnotate :: (ann -> ann') -> Doc ann -> Doc ann'
    """  #450 (line in Coconut source)
    return _coconut_tail_call(alterAnnotations, lambda a: (func(a),), doc)  #451 (line in Coconut source)


# Layout:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reAnnotate)  #456 (line in Coconut source)

class _coconut_case_data_PageWidth(_coconut.case_data):  #457 (line in Coconut source)
    """
    data PageWidth = AvailablePerLine Int Double | Unbounded
    """  #460 (line in Coconut source)
    __slots__ = ()  #457 (line in Coconut source)
_coconut_case_data_PageWidth.__name__ = _coconut_case_data_PageWidth.__qualname__ = _coconut_py_str('PageWidth')  #457 (line in Coconut source)
class AvailablePerLine(_coconut.typing.NamedTuple("AvailablePerLine", [("lineLength", 'int'), ("ribbonFraction", 'float')]), _coconut_case_data_PageWidth, _coconut.case_data_variant):  #461 (line in Coconut source)
    __slots__ = ()  #461 (line in Coconut source)
    _coconut_is_data = True  #461 (line in Coconut source)
    __match_args__ = ('lineLength', 'ribbonFraction')  #461 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #461 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #461 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #461 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #461 (line in Coconut source)
    def __eq__(self, other):  #461 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #461 (line in Coconut source)
    def __hash__(self):  #461 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #461 (line in Coconut source)

class Unbounded(_coconut.collections.namedtuple("Unbounded", ()), _coconut_case_data_PageWidth, _coconut.case_data_variant):  #462 (line in Coconut source)
    __slots__ = ()  #462 (line in Coconut source)
    _coconut_is_data = True  #462 (line in Coconut source)
    __match_args__ = ()  #462 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #462 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #462 (line in Coconut source)
    def __eq__(self, other):  #462 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #462 (line in Coconut source)
    def __hash__(self):  #462 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #462 (line in Coconut source)



if TYPE_CHECKING:  #457 (line in Coconut source)
    PageWidth = AvailablePerLine | Unbounded  #457 (line in Coconut source)
else:  #457 (line in Coconut source)
    PageWidth = _coconut_case_data_PageWidth  #457 (line in Coconut source)

class LayoutOptions(_coconut.typing.NamedTuple("LayoutOptions", [("layoutPageWidth", 'PageWidth')])):  #465 (line in Coconut source)
    __slots__ = ()  #465 (line in Coconut source)
    _coconut_is_data = True  #465 (line in Coconut source)
    __match_args__ = ('layoutPageWidth',)  #465 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #465 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #465 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #465 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #465 (line in Coconut source)
    def __eq__(self, other):  #465 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #465 (line in Coconut source)
    def __hash__(self):  #465 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #465 (line in Coconut source)


#: defaultLayoutOptions :: LayoutOptions
#: -- 80 columns
defaultLayoutOptions: LayoutOptions = LayoutOptions(AvailablePerLine(80, 1.0))  #469 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #469 (line in Coconut source)


class _coconut_case_data_SimpleDoc(_coconut.case_data):  #472 (line in Coconut source)
    """
    the elements of a SimpleDocStream, which here is a tuple of them
    """  #475 (line in Coconut source)
    __slots__ = ()  #472 (line in Coconut source)
_coconut_case_data_SimpleDoc.__name__ = _coconut_case_data_SimpleDoc.__qualname__ = _coconut_py_str('SimpleDoc')  #472 (line in Coconut source)
class SText(_coconut.typing.NamedTuple("SText", [("text", 'str')]), _coconut_case_data_SimpleDoc, _coconut.case_data_variant):  #476 (line in Coconut source)
    __slots__ = ()  #476 (line in Coconut source)
    _coconut_is_data = True  #476 (line in Coconut source)
    __match_args__ = ('text',)  #476 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #476 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #476 (line in Coconut source)
    def __eq__(self, other):  #476 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #476 (line in Coconut source)
    def __hash__(self):  #476 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #476 (line in Coconut source)

class SLine(_coconut.typing.NamedTuple("SLine", [("indent", 'int')]), _coconut_case_data_SimpleDoc, _coconut.case_data_variant):  #477 (line in Coconut source)
    __slots__ = ()  #477 (line in Coconut source)
    _coconut_is_data = True  #477 (line in Coconut source)
    __match_args__ = ('indent',)  #477 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #477 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #477 (line in Coconut source)
    def __eq__(self, other):  #477 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #477 (line in Coconut source)
    def __hash__(self):  #477 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #477 (line in Coconut source)

class SAnnPush(_coconut.typing.NamedTuple("SAnnPush", [("ann", 'T.Any')]), _coconut_case_data_SimpleDoc, _coconut.case_data_variant):  #478 (line in Coconut source)
    __slots__ = ()  #478 (line in Coconut source)
    _coconut_is_data = True  #478 (line in Coconut source)
    __match_args__ = ('ann',)  #478 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #478 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #478 (line in Coconut source)
    def __eq__(self, other):  #478 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #478 (line in Coconut source)
    def __hash__(self):  #478 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #478 (line in Coconut source)

class SAnnPop(_coconut.collections.namedtuple("SAnnPop", ()), _coconut_case_data_SimpleDoc, _coconut.case_data_variant):  #479 (line in Coconut source)
    __slots__ = ()  #479 (line in Coconut source)
    _coconut_is_data = True  #479 (line in Coconut source)
    __match_args__ = ()  #479 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #479 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #479 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #479 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #479 (line in Coconut source)
    def __eq__(self, other):  #479 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #479 (line in Coconut source)
    def __hash__(self):  #479 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #479 (line in Coconut source)



if TYPE_CHECKING:  #472 (line in Coconut source)
    SimpleDoc = SText | SLine | SAnnPush | SAnnPop  #472 (line in Coconut source)
else:  #472 (line in Coconut source)
    SimpleDoc = _coconut_case_data_SimpleDoc  #472 (line in Coconut source)

SimpleDocStream = T.Tuple[SimpleDoc, ...]  #482 (line in Coconut source)


# The engine's stack is a linked list (item, rest) of these:
class _Item(_coconut.typing.NamedTuple("_Item", [("indent", 'int'), ("flat", 'bool'), ("alter", 'T.Callable[[T.Any,], T.Sequence[T.Any]]'), ("doc", 'Doc')])):  #486 (line in Coconut source)
    __slots__ = ()  #486 (line in Coconut source)
    _coconut_is_data = True  #486 (line in Coconut source)
    __match_args__ = ('indent', 'flat', 'alter', 'doc')  #486 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #486 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #486 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #486 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #486 (line in Coconut source)
    def __eq__(self, other):  #486 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #486 (line in Coconut source)
    def __hash__(self):  #486 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #486 (line in Coconut source)

class _Undo(_coconut.typing.NamedTuple("_Undo", [("count", 'int')])):  #487 (line in Coconut source)
    __slots__ = ()  #487 (line in Coconut source)
    _coconut_is_data = True  #487 (line in Coconut source)
    __match_args__ = ('count',)  #487 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #487 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #487 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #487 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #487 (line in Coconut source)
    def __eq__(self, other):  #487 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #487 (line in Coconut source)
    def __hash__(self):  #487 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #487 (line in Coconut source)



def _single(ann: T.Any) -> T.Sequence[T.Any]:  #490 (line in Coconut source)
    return (ann,)  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_single)  #492 (line in Coconut source)

@_coconut_tco  #493 (line in Coconut source)
def _limit(page: T.Optional[PageWidth], nl: int) -> float:  #493 (line in Coconut source)
    """The last column the current line may reach."""  #494 (line in Coconut source)
    _coconut_case_match_to_1 = page  #495 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #496 (line in Coconut source)
    if TYPE_CHECKING:  #496 (line in Coconut source)
        w = _coconut_sentinel  #496 (line in Coconut source)
        r = _coconut_sentinel  #496 (line in Coconut source)
    _coconut_match_temp_14 = AvailablePerLine  #496 (line in Coconut source)
    _coconut_match_temp_13 = _coconut.getattr(_coconut_match_temp_14, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_14)  #496 (line in Coconut source)
    _coconut_case_match_check_1 = True  #496 (line in Coconut source)
    if _coconut_case_match_check_1:  #496 (line in Coconut source)
        _coconut_case_match_check_1 = False  #496 (line in Coconut source)
        if not _coconut_case_match_check_1:  #496 (line in Coconut source)
            _coconut_match_set_name_w = _coconut_sentinel  #496 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_sentinel  #496 (line in Coconut source)
            if (_coconut_match_temp_13) and (_coconut.isinstance(_coconut_case_match_to_1, AvailablePerLine)) and (_coconut.len(_coconut_case_match_to_1) >= 2):  #496 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_case_match_to_1[0]  #496 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_case_match_to_1[1]  #496 (line in Coconut source)
                _coconut_match_temp_15 = _coconut.len(_coconut_case_match_to_1) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {}) and _coconut_case_match_to_1[i] == _coconut.getattr(_coconut_case_match_to_1, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_1, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_1, "__match_args__") else _coconut.len(_coconut_case_match_to_1) == 2  #496 (line in Coconut source)
                if _coconut_match_temp_15:  #496 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #496 (line in Coconut source)
            if _coconut_case_match_check_1:  #496 (line in Coconut source)
                if _coconut_match_set_name_w is not _coconut_sentinel:  #496 (line in Coconut source)
                    w = _coconut_match_set_name_w  #496 (line in Coconut source)
                if _coconut_match_set_name_r is not _coconut_sentinel:  #496 (line in Coconut source)
                    r = _coconut_match_set_name_r  #496 (line in Coconut source)

        if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #496 (line in Coconut source)
            if (not _coconut_match_temp_13) and (_coconut.isinstance(_coconut_case_match_to_1, AvailablePerLine)):  #496 (line in Coconut source)
                _coconut_case_match_check_1 = True  #496 (line in Coconut source)
            if _coconut_case_match_check_1:  #496 (line in Coconut source)
                _coconut_case_match_check_1 = False  #496 (line in Coconut source)
                if not _coconut_case_match_check_1 and not TYPE_CHECKING:  #496 (line in Coconut source)
                    if _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #496 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'AvailablePerLine' only supports 1)")  #496 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #496 (line in Coconut source)

                if not _coconut_case_match_check_1:  #496 (line in Coconut source)
                    _coconut_match_set_name_w = _coconut_sentinel  #496 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #496 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_1) in _coconut_self_match_types:  #496 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut.getattr(AvailablePerLine, '__match_args__', ())  # type: _coconut.typing.Any  #496 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_16, _coconut.tuple):  #496 (line in Coconut source)
                            raise _coconut.TypeError("AvailablePerLine.__match_args__ must be a tuple")  #496 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_16) < 2:  #496 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; 'AvailablePerLine' only supports %s)" % (_coconut.len(_coconut_match_temp_16),))  #496 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_16[0], _coconut_sentinel)  #496 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut.getattr(_coconut_case_match_to_1, _coconut_match_temp_16[1], _coconut_sentinel)  #496 (line in Coconut source)
                        if (_coconut_match_temp_17 is not _coconut_sentinel) and (_coconut_match_temp_18 is not _coconut_sentinel):  #496 (line in Coconut source)
                            _coconut_match_set_name_w = _coconut_match_temp_17  #496 (line in Coconut source)
                            _coconut_match_set_name_r = _coconut_match_temp_18  #496 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #496 (line in Coconut source)
                    if _coconut_case_match_check_1:  #496 (line in Coconut source)
                        if _coconut_match_set_name_w is not _coconut_sentinel:  #496 (line in Coconut source)
                            w = _coconut_match_set_name_w  #496 (line in Coconut source)
                        if _coconut_match_set_name_r is not _coconut_sentinel:  #496 (line in Coconut source)
                            r = _coconut_match_set_name_r  #496 (line in Coconut source)




    if _coconut_case_match_check_1 is True:  #496 (line in Coconut source)
        return _coconut_tail_call(min, w, nl + max(0, min(w, _math.floor(w * r))))  #497 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #498 (line in Coconut source)
        _coconut_case_match_check_1 = True  #498 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #498 (line in Coconut source)
            return _math.inf  #499 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #495 (line in Coconut source)
        if TYPE_CHECKING:  #495 (line in Coconut source)
            _coconut.match_already_handled()  #495 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limit)  #501 (line in Coconut source)

@_coconut_tco  #502 (line in Coconut source)
def _layout(page: T.Optional[PageWidth], doc: Doc) -> SimpleDocStream:  #502 (line in Coconut source)
# page is None for layoutCompact
    return _coconut_tail_call((_fix_trailing), _best(page, 0, 0, (_Item(0, False, _single, doc), ()), ()))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_layout)  #506 (line in Coconut source)

@_coconut_tco  #507 (line in Coconut source)
def _best(page: T.Optional[PageWidth], nl: int, cc: int, stack: T.Any, out: T.Any) -> T.Any:  #507 (line in Coconut source)
    """Lay out the items on stack, consing the elements onto out (reversed)."""  #508 (line in Coconut source)
    while True:  #509 (line in Coconut source)
        if not stack:  #509 (line in Coconut source)
            return out  #510 (line in Coconut source)
        top, rest = stack  #511 (line in Coconut source)
        if (isinstance)(top, _Undo):  #512 (line in Coconut source)
            try:  #513 (line in Coconut source)
                _coconut_tre_check_0 = _best is _coconut_recursive_func_49  #513 (line in Coconut source)
            except _coconut.NameError:  #513 (line in Coconut source)
                _coconut_tre_check_0 = False  #513 (line in Coconut source)
            if _coconut_tre_check_0:  #513 (line in Coconut source)
                (page, nl, cc, stack, out,) = (page, nl, cc, rest, _cons_n(SAnnPop(), top.count, out),)  #513 (line in Coconut source)
                continue  #513 (line in Coconut source)
            else:  #513 (line in Coconut source)
                return _coconut_tail_call(_best, page, nl, cc, rest, _cons_n(SAnnPop(), top.count, out))  #513 (line in Coconut source)

        return _coconut_tail_call(_best_item, page, nl, cc, top, rest, out)  #514 (line in Coconut source)
        return None  #515 (line in Coconut source)


_coconut_recursive_func_49 = _best  #515 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best)  #516 (line in Coconut source)

def _cons_n(x: T.Any, n: int, out: T.Any) -> T.Any:  #517 (line in Coconut source)
    return out if n == 0 else _cons_n(x, n - 1, (x, out))  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_n)  #519 (line in Coconut source)

def _push(item: _Item, doc: T.Any, rest: T.Any) -> T.Any:  #520 (line in Coconut source)
    return (item._replace(doc=doc), rest)  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #522 (line in Coconut source)

@_coconut_tco  #523 (line in Coconut source)
def _best_item(page: T.Optional[PageWidth], nl: int, cc: int, item: _Item, rest: T.Any, out: T.Any) -> T.Any:  #523 (line in Coconut source)
    i, flat, alter, doc = item  #524 (line in Coconut source)
    _coconut_case_match_to_2 = doc  #525 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #526 (line in Coconut source)
    _coconut_match_temp_20 = _Empty  #526 (line in Coconut source)
    _coconut_match_temp_19 = _coconut.getattr(_coconut_match_temp_20, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_20)  #526 (line in Coconut source)
    _coconut_case_match_check_2 = True  #526 (line in Coconut source)
    if _coconut_case_match_check_2:  #526 (line in Coconut source)
        _coconut_case_match_check_2 = False  #526 (line in Coconut source)
        if not _coconut_case_match_check_2:  #526 (line in Coconut source)
            if (_coconut_match_temp_19) and (_coconut.isinstance(_coconut_case_match_to_2, _Empty)):  #526 (line in Coconut source)
                _coconut_match_temp_21 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 0  #526 (line in Coconut source)
                if _coconut_match_temp_21:  #526 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #526 (line in Coconut source)

        if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #526 (line in Coconut source)
            if (not _coconut_match_temp_19) and (_coconut.isinstance(_coconut_case_match_to_2, _Empty)):  #526 (line in Coconut source)
                _coconut_case_match_check_2 = True  #526 (line in Coconut source)
            if _coconut_case_match_check_2:  #526 (line in Coconut source)
                _coconut_case_match_check_2 = False  #526 (line in Coconut source)
                if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #526 (line in Coconut source)
                    if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #526 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #526 (line in Coconut source)

                if not _coconut_case_match_check_2:  #526 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #526 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut.getattr(_Empty, '__match_args__', ())  # type: _coconut.typing.Any  #526 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_22, _coconut.tuple):  #526 (line in Coconut source)
                            raise _coconut.TypeError("_Empty.__match_args__ must be a tuple")  #526 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_22) < 0:  #526 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_Empty' only supports %s)" % (_coconut.len(_coconut_match_temp_22),))  #526 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #526 (line in Coconut source)




    if _coconut_case_match_check_2 is True:  #526 (line in Coconut source)
        return _coconut_tail_call(_best, page, nl, cc, rest, out)  #527 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #528 (line in Coconut source)
        if TYPE_CHECKING:  #528 (line in Coconut source)
            t = _coconut_sentinel  #528 (line in Coconut source)
        _coconut_match_temp_24 = _Text  #528 (line in Coconut source)
        _coconut_match_temp_23 = _coconut.getattr(_coconut_match_temp_24, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_24)  #528 (line in Coconut source)
        _coconut_case_match_check_2 = True  #528 (line in Coconut source)
        if _coconut_case_match_check_2:  #528 (line in Coconut source)
            _coconut_case_match_check_2 = False  #528 (line in Coconut source)
            if not _coconut_case_match_check_2:  #528 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #528 (line in Coconut source)
                if (_coconut_match_temp_23) and (_coconut.isinstance(_coconut_case_match_to_2, _Text)) and (_coconut.len(_coconut_case_match_to_2) >= 1):  #528 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_case_match_to_2[0]  #528 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 1  #528 (line in Coconut source)
                    if _coconut_match_temp_25:  #528 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #528 (line in Coconut source)
                if _coconut_case_match_check_2:  #528 (line in Coconut source)
                    if _coconut_match_set_name_t is not _coconut_sentinel:  #528 (line in Coconut source)
                        t = _coconut_match_set_name_t  #528 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #528 (line in Coconut source)
                if (not _coconut_match_temp_23) and (_coconut.isinstance(_coconut_case_match_to_2, _Text)):  #528 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #528 (line in Coconut source)
                if _coconut_case_match_check_2:  #528 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #528 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #528 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_sentinel  #528 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #528 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_case_match_to_2  #528 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #528 (line in Coconut source)
                        if _coconut_case_match_check_2:  #528 (line in Coconut source)
                            if _coconut_match_set_name_t is not _coconut_sentinel:  #528 (line in Coconut source)
                                t = _coconut_match_set_name_t  #528 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #528 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_sentinel  #528 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #528 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut.getattr(_Text, '__match_args__', ())  # type: _coconut.typing.Any  #528 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_26, _coconut.tuple):  #528 (line in Coconut source)
                                raise _coconut.TypeError("_Text.__match_args__ must be a tuple")  #528 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_26) < 1:  #528 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Text' only supports %s)" % (_coconut.len(_coconut_match_temp_26),))  #528 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_26[0], _coconut_sentinel)  #528 (line in Coconut source)
                            if _coconut_match_temp_27 is not _coconut_sentinel:  #528 (line in Coconut source)
                                _coconut_match_set_name_t = _coconut_match_temp_27  #528 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #528 (line in Coconut source)
                        if _coconut_case_match_check_2:  #528 (line in Coconut source)
                            if _coconut_match_set_name_t is not _coconut_sentinel:  #528 (line in Coconut source)
                                t = _coconut_match_set_name_t  #528 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #528 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc + len(t), rest, (SText(t), out))  #529 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #530 (line in Coconut source)
        _coconut_match_temp_29 = _Line  #530 (line in Coconut source)
        _coconut_match_temp_28 = _coconut.getattr(_coconut_match_temp_29, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_29)  #530 (line in Coconut source)
        _coconut_case_match_check_2 = True  #530 (line in Coconut source)
        if _coconut_case_match_check_2:  #530 (line in Coconut source)
            _coconut_case_match_check_2 = False  #530 (line in Coconut source)
            if not _coconut_case_match_check_2:  #530 (line in Coconut source)
                if (_coconut_match_temp_28) and (_coconut.isinstance(_coconut_case_match_to_2, _Line)):  #530 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 0  #530 (line in Coconut source)
                    if _coconut_match_temp_30:  #530 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #530 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #530 (line in Coconut source)
                if (not _coconut_match_temp_28) and (_coconut.isinstance(_coconut_case_match_to_2, _Line)):  #530 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #530 (line in Coconut source)
                if _coconut_case_match_check_2:  #530 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #530 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #530 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #530 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #530 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #530 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #530 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut.getattr(_Line, '__match_args__', ())  # type: _coconut.typing.Any  #530 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_31, _coconut.tuple):  #530 (line in Coconut source)
                                raise _coconut.TypeError("_Line.__match_args__ must be a tuple")  #530 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_31) < 0:  #530 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_Line' only supports %s)" % (_coconut.len(_coconut_match_temp_31),))  #530 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #530 (line in Coconut source)




        if _coconut_case_match_check_2 and not (not flat):  #530 (line in Coconut source)
            _coconut_case_match_check_2 = False  #530 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #530 (line in Coconut source)
            return _coconut_tail_call(_best, page, i, i, rest, (SLine(i), out))  #531 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #532 (line in Coconut source)
        if TYPE_CHECKING:  #532 (line in Coconut source)
            default = _coconut_sentinel  #532 (line in Coconut source)
            flat_doc = _coconut_sentinel  #532 (line in Coconut source)
        _coconut_match_temp_33 = _FlatAlt  #532 (line in Coconut source)
        _coconut_match_temp_32 = _coconut.getattr(_coconut_match_temp_33, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_33)  #532 (line in Coconut source)
        _coconut_case_match_check_2 = True  #532 (line in Coconut source)
        if _coconut_case_match_check_2:  #532 (line in Coconut source)
            _coconut_case_match_check_2 = False  #532 (line in Coconut source)
            if not _coconut_case_match_check_2:  #532 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_sentinel  #532 (line in Coconut source)
                _coconut_match_set_name_flat_doc = _coconut_sentinel  #532 (line in Coconut source)
                if (_coconut_match_temp_32) and (_coconut.isinstance(_coconut_case_match_to_2, _FlatAlt)) and (_coconut.len(_coconut_case_match_to_2) >= 2):  #532 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_case_match_to_2[0]  #532 (line in Coconut source)
                    _coconut_match_set_name_flat_doc = _coconut_case_match_to_2[1]  #532 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 2  #532 (line in Coconut source)
                    if _coconut_match_temp_34:  #532 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #532 (line in Coconut source)
                if _coconut_case_match_check_2:  #532 (line in Coconut source)
                    if _coconut_match_set_name_default is not _coconut_sentinel:  #532 (line in Coconut source)
                        default = _coconut_match_set_name_default  #532 (line in Coconut source)
                    if _coconut_match_set_name_flat_doc is not _coconut_sentinel:  #532 (line in Coconut source)
                        flat_doc = _coconut_match_set_name_flat_doc  #532 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #532 (line in Coconut source)
                if (not _coconut_match_temp_32) and (_coconut.isinstance(_coconut_case_match_to_2, _FlatAlt)):  #532 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #532 (line in Coconut source)
                if _coconut_case_match_check_2:  #532 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #532 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #532 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #532 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FlatAlt' only supports 1)")  #532 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #532 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #532 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_sentinel  #532 (line in Coconut source)
                        _coconut_match_set_name_flat_doc = _coconut_sentinel  #532 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #532 (line in Coconut source)
                            _coconut_match_temp_35 = _coconut.getattr(_FlatAlt, '__match_args__', ())  # type: _coconut.typing.Any  #532 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_35, _coconut.tuple):  #532 (line in Coconut source)
                                raise _coconut.TypeError("_FlatAlt.__match_args__ must be a tuple")  #532 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_35) < 2:  #532 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FlatAlt' only supports %s)" % (_coconut.len(_coconut_match_temp_35),))  #532 (line in Coconut source)
                            _coconut_match_temp_36 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_35[0], _coconut_sentinel)  #532 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_35[1], _coconut_sentinel)  #532 (line in Coconut source)
                            if (_coconut_match_temp_36 is not _coconut_sentinel) and (_coconut_match_temp_37 is not _coconut_sentinel):  #532 (line in Coconut source)
                                _coconut_match_set_name_default = _coconut_match_temp_36  #532 (line in Coconut source)
                                _coconut_match_set_name_flat_doc = _coconut_match_temp_37  #532 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #532 (line in Coconut source)
                        if _coconut_case_match_check_2:  #532 (line in Coconut source)
                            if _coconut_match_set_name_default is not _coconut_sentinel:  #532 (line in Coconut source)
                                default = _coconut_match_set_name_default  #532 (line in Coconut source)
                            if _coconut_match_set_name_flat_doc is not _coconut_sentinel:  #532 (line in Coconut source)
                                flat_doc = _coconut_match_set_name_flat_doc  #532 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #532 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc, _push(item, flat_doc if flat else default, rest), out)  #533 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #534 (line in Coconut source)
        if TYPE_CHECKING:  #534 (line in Coconut source)
            left = _coconut_sentinel  #534 (line in Coconut source)
            right = _coconut_sentinel  #534 (line in Coconut source)
        _coconut_match_temp_39 = _Cat  #534 (line in Coconut source)
        _coconut_match_temp_38 = _coconut.getattr(_coconut_match_temp_39, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_39)  #534 (line in Coconut source)
        _coconut_case_match_check_2 = True  #534 (line in Coconut source)
        if _coconut_case_match_check_2:  #534 (line in Coconut source)
            _coconut_case_match_check_2 = False  #534 (line in Coconut source)
            if not _coconut_case_match_check_2:  #534 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #534 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #534 (line in Coconut source)
                if (_coconut_match_temp_38) and (_coconut.isinstance(_coconut_case_match_to_2, _Cat)) and (_coconut.len(_coconut_case_match_to_2) >= 2):  #534 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_case_match_to_2[0]  #534 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_case_match_to_2[1]  #534 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 2  #534 (line in Coconut source)
                    if _coconut_match_temp_40:  #534 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #534 (line in Coconut source)
                if _coconut_case_match_check_2:  #534 (line in Coconut source)
                    if _coconut_match_set_name_left is not _coconut_sentinel:  #534 (line in Coconut source)
                        left = _coconut_match_set_name_left  #534 (line in Coconut source)
                    if _coconut_match_set_name_right is not _coconut_sentinel:  #534 (line in Coconut source)
                        right = _coconut_match_set_name_right  #534 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #534 (line in Coconut source)
                if (not _coconut_match_temp_38) and (_coconut.isinstance(_coconut_case_match_to_2, _Cat)):  #534 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #534 (line in Coconut source)
                if _coconut_case_match_check_2:  #534 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #534 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #534 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #534 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Cat' only supports 1)")  #534 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #534 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #534 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #534 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #534 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #534 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut.getattr(_Cat, '__match_args__', ())  # type: _coconut.typing.Any  #534 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_41, _coconut.tuple):  #534 (line in Coconut source)
                                raise _coconut.TypeError("_Cat.__match_args__ must be a tuple")  #534 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_41) < 2:  #534 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Cat' only supports %s)" % (_coconut.len(_coconut_match_temp_41),))  #534 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_41[0], _coconut_sentinel)  #534 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_41[1], _coconut_sentinel)  #534 (line in Coconut source)
                            if (_coconut_match_temp_42 is not _coconut_sentinel) and (_coconut_match_temp_43 is not _coconut_sentinel):  #534 (line in Coconut source)
                                _coconut_match_set_name_left = _coconut_match_temp_42  #534 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_43  #534 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #534 (line in Coconut source)
                        if _coconut_case_match_check_2:  #534 (line in Coconut source)
                            if _coconut_match_set_name_left is not _coconut_sentinel:  #534 (line in Coconut source)
                                left = _coconut_match_set_name_left  #534 (line in Coconut source)
                            if _coconut_match_set_name_right is not _coconut_sentinel:  #534 (line in Coconut source)
                                right = _coconut_match_set_name_right  #534 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #534 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc, _push(item, left, _push(item, right, rest)), out)  #535 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #536 (line in Coconut source)
        if TYPE_CHECKING:  #536 (line in Coconut source)
            j = _coconut_sentinel  #536 (line in Coconut source)
            nested = _coconut_sentinel  #536 (line in Coconut source)
        _coconut_match_temp_45 = _Nest  #536 (line in Coconut source)
        _coconut_match_temp_44 = _coconut.getattr(_coconut_match_temp_45, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_45)  #536 (line in Coconut source)
        _coconut_case_match_check_2 = True  #536 (line in Coconut source)
        if _coconut_case_match_check_2:  #536 (line in Coconut source)
            _coconut_case_match_check_2 = False  #536 (line in Coconut source)
            if not _coconut_case_match_check_2:  #536 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_sentinel  #536 (line in Coconut source)
                _coconut_match_set_name_nested = _coconut_sentinel  #536 (line in Coconut source)
                if (_coconut_match_temp_44) and (_coconut.isinstance(_coconut_case_match_to_2, _Nest)) and (_coconut.len(_coconut_case_match_to_2) >= 2):  #536 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_case_match_to_2[0]  #536 (line in Coconut source)
                    _coconut_match_set_name_nested = _coconut_case_match_to_2[1]  #536 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 2  #536 (line in Coconut source)
                    if _coconut_match_temp_46:  #536 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #536 (line in Coconut source)
                if _coconut_case_match_check_2:  #536 (line in Coconut source)
                    if _coconut_match_set_name_j is not _coconut_sentinel:  #536 (line in Coconut source)
                        j = _coconut_match_set_name_j  #536 (line in Coconut source)
                    if _coconut_match_set_name_nested is not _coconut_sentinel:  #536 (line in Coconut source)
                        nested = _coconut_match_set_name_nested  #536 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #536 (line in Coconut source)
                if (not _coconut_match_temp_44) and (_coconut.isinstance(_coconut_case_match_to_2, _Nest)):  #536 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #536 (line in Coconut source)
                if _coconut_case_match_check_2:  #536 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #536 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #536 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #536 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports 1)")  #536 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #536 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #536 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_sentinel  #536 (line in Coconut source)
                        _coconut_match_set_name_nested = _coconut_sentinel  #536 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #536 (line in Coconut source)
                            _coconut_match_temp_47 = _coconut.getattr(_Nest, '__match_args__', ())  # type: _coconut.typing.Any  #536 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_47, _coconut.tuple):  #536 (line in Coconut source)
                                raise _coconut.TypeError("_Nest.__match_args__ must be a tuple")  #536 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_47) < 2:  #536 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports %s)" % (_coconut.len(_coconut_match_temp_47),))  #536 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_47[0], _coconut_sentinel)  #536 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_47[1], _coconut_sentinel)  #536 (line in Coconut source)
                            if (_coconut_match_temp_48 is not _coconut_sentinel) and (_coconut_match_temp_49 is not _coconut_sentinel):  #536 (line in Coconut source)
                                _coconut_match_set_name_j = _coconut_match_temp_48  #536 (line in Coconut source)
                                _coconut_match_set_name_nested = _coconut_match_temp_49  #536 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #536 (line in Coconut source)
                        if _coconut_case_match_check_2:  #536 (line in Coconut source)
                            if _coconut_match_set_name_j is not _coconut_sentinel:  #536 (line in Coconut source)
                                j = _coconut_match_set_name_j  #536 (line in Coconut source)
                            if _coconut_match_set_name_nested is not _coconut_sentinel:  #536 (line in Coconut source)
                                nested = _coconut_match_set_name_nested  #536 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #536 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc, (_Item(i if page is None else i + j, flat, alter, nested), rest), out)  #537 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #538 (line in Coconut source)
        if TYPE_CHECKING:  #538 (line in Coconut source)
            x = _coconut_sentinel  #538 (line in Coconut source)
            y = _coconut_sentinel  #538 (line in Coconut source)
        _coconut_match_temp_51 = _Union  #538 (line in Coconut source)
        _coconut_match_temp_50 = _coconut.getattr(_coconut_match_temp_51, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_51, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_51)  #538 (line in Coconut source)
        _coconut_case_match_check_2 = True  #538 (line in Coconut source)
        if _coconut_case_match_check_2:  #538 (line in Coconut source)
            _coconut_case_match_check_2 = False  #538 (line in Coconut source)
            if not _coconut_case_match_check_2:  #538 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #538 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #538 (line in Coconut source)
                if (_coconut_match_temp_50) and (_coconut.isinstance(_coconut_case_match_to_2, _Union)) and (_coconut.len(_coconut_case_match_to_2) >= 2):  #538 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_2[0]  #538 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_case_match_to_2[1]  #538 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 2  #538 (line in Coconut source)
                    if _coconut_match_temp_52:  #538 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #538 (line in Coconut source)
                if _coconut_case_match_check_2:  #538 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #538 (line in Coconut source)
                        x = _coconut_match_set_name_x  #538 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #538 (line in Coconut source)
                        y = _coconut_match_set_name_y  #538 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #538 (line in Coconut source)
                if (not _coconut_match_temp_50) and (_coconut.isinstance(_coconut_case_match_to_2, _Union)):  #538 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #538 (line in Coconut source)
                if _coconut_case_match_check_2:  #538 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #538 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #538 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #538 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Union' only supports 1)")  #538 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #538 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #538 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #538 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #538 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #538 (line in Coconut source)
                            _coconut_match_temp_53 = _coconut.getattr(_Union, '__match_args__', ())  # type: _coconut.typing.Any  #538 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_53, _coconut.tuple):  #538 (line in Coconut source)
                                raise _coconut.TypeError("_Union.__match_args__ must be a tuple")  #538 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_53) < 2:  #538 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Union' only supports %s)" % (_coconut.len(_coconut_match_temp_53),))  #538 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_53[0], _coconut_sentinel)  #538 (line in Coconut source)
                            _coconut_match_temp_55 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_53[1], _coconut_sentinel)  #538 (line in Coconut source)
                            if (_coconut_match_temp_54 is not _coconut_sentinel) and (_coconut_match_temp_55 is not _coconut_sentinel):  #538 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_54  #538 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_55  #538 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #538 (line in Coconut source)
                        if _coconut_case_match_check_2:  #538 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #538 (line in Coconut source)
                                x = _coconut_match_set_name_x  #538 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #538 (line in Coconut source)
                                y = _coconut_match_set_name_y  #538 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #538 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc, _push(item, x, rest) if flat else _choose(page, nl, cc, item, x, y, rest), out)  #539 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #540 (line in Coconut source)
        if TYPE_CHECKING:  #540 (line in Coconut source)
            at_column = _coconut_sentinel  #540 (line in Coconut source)
        _coconut_match_temp_57 = _Column  #540 (line in Coconut source)
        _coconut_match_temp_56 = _coconut.getattr(_coconut_match_temp_57, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_57)  #540 (line in Coconut source)
        _coconut_case_match_check_2 = True  #540 (line in Coconut source)
        if _coconut_case_match_check_2:  #540 (line in Coconut source)
            _coconut_case_match_check_2 = False  #540 (line in Coconut source)
            if not _coconut_case_match_check_2:  #540 (line in Coconut source)
                _coconut_match_set_name_at_column = _coconut_sentinel  #540 (line in Coconut source)
                if (_coconut_match_temp_56) and (_coconut.isinstance(_coconut_case_match_to_2, _Column)) and (_coconut.len(_coconut_case_match_to_2) >= 1):  #540 (line in Coconut source)
                    _coconut_match_set_name_at_column = _coconut_case_match_to_2[0]  #540 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 1  #540 (line in Coconut source)
                    if _coconut_match_temp_58:  #540 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #540 (line in Coconut source)
                if _coconut_case_match_check_2:  #540 (line in Coconut source)
                    if _coconut_match_set_name_at_column is not _coconut_sentinel:  #540 (line in Coconut source)
                        at_column = _coconut_match_set_name_at_column  #540 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #540 (line in Coconut source)
                if (not _coconut_match_temp_56) and (_coconut.isinstance(_coconut_case_match_to_2, _Column)):  #540 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #540 (line in Coconut source)
                if _coconut_case_match_check_2:  #540 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #540 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #540 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_sentinel  #540 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #540 (line in Coconut source)
                            _coconut_match_set_name_at_column = _coconut_case_match_to_2  #540 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #540 (line in Coconut source)
                        if _coconut_case_match_check_2:  #540 (line in Coconut source)
                            if _coconut_match_set_name_at_column is not _coconut_sentinel:  #540 (line in Coconut source)
                                at_column = _coconut_match_set_name_at_column  #540 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #540 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_sentinel  #540 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #540 (line in Coconut source)
                            _coconut_match_temp_59 = _coconut.getattr(_Column, '__match_args__', ())  # type: _coconut.typing.Any  #540 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_59, _coconut.tuple):  #540 (line in Coconut source)
                                raise _coconut.TypeError("_Column.__match_args__ must be a tuple")  #540 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_59) < 1:  #540 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Column' only supports %s)" % (_coconut.len(_coconut_match_temp_59),))  #540 (line in Coconut source)
                            _coconut_match_temp_60 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_59[0], _coconut_sentinel)  #540 (line in Coconut source)
                            if _coconut_match_temp_60 is not _coconut_sentinel:  #540 (line in Coconut source)
                                _coconut_match_set_name_at_column = _coconut_match_temp_60  #540 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #540 (line in Coconut source)
                        if _coconut_case_match_check_2:  #540 (line in Coconut source)
                            if _coconut_match_set_name_at_column is not _coconut_sentinel:  #540 (line in Coconut source)
                                at_column = _coconut_match_set_name_at_column  #540 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #540 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc, _push(item, at_column(cc), rest), out)  #541 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #542 (line in Coconut source)
        if TYPE_CHECKING:  #542 (line in Coconut source)
            at_nesting = _coconut_sentinel  #542 (line in Coconut source)
        _coconut_match_temp_62 = _Nesting  #542 (line in Coconut source)
        _coconut_match_temp_61 = _coconut.getattr(_coconut_match_temp_62, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_62, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_62)  #542 (line in Coconut source)
        _coconut_case_match_check_2 = True  #542 (line in Coconut source)
        if _coconut_case_match_check_2:  #542 (line in Coconut source)
            _coconut_case_match_check_2 = False  #542 (line in Coconut source)
            if not _coconut_case_match_check_2:  #542 (line in Coconut source)
                _coconut_match_set_name_at_nesting = _coconut_sentinel  #542 (line in Coconut source)
                if (_coconut_match_temp_61) and (_coconut.isinstance(_coconut_case_match_to_2, _Nesting)) and (_coconut.len(_coconut_case_match_to_2) >= 1):  #542 (line in Coconut source)
                    _coconut_match_set_name_at_nesting = _coconut_case_match_to_2[0]  #542 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 1  #542 (line in Coconut source)
                    if _coconut_match_temp_63:  #542 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #542 (line in Coconut source)
                if _coconut_case_match_check_2:  #542 (line in Coconut source)
                    if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #542 (line in Coconut source)
                        at_nesting = _coconut_match_set_name_at_nesting  #542 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #542 (line in Coconut source)
                if (not _coconut_match_temp_61) and (_coconut.isinstance(_coconut_case_match_to_2, _Nesting)):  #542 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #542 (line in Coconut source)
                if _coconut_case_match_check_2:  #542 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #542 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #542 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_sentinel  #542 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #542 (line in Coconut source)
                            _coconut_match_set_name_at_nesting = _coconut_case_match_to_2  #542 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #542 (line in Coconut source)
                        if _coconut_case_match_check_2:  #542 (line in Coconut source)
                            if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #542 (line in Coconut source)
                                at_nesting = _coconut_match_set_name_at_nesting  #542 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #542 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_sentinel  #542 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #542 (line in Coconut source)
                            _coconut_match_temp_64 = _coconut.getattr(_Nesting, '__match_args__', ())  # type: _coconut.typing.Any  #542 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_64, _coconut.tuple):  #542 (line in Coconut source)
                                raise _coconut.TypeError("_Nesting.__match_args__ must be a tuple")  #542 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_64) < 1:  #542 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Nesting' only supports %s)" % (_coconut.len(_coconut_match_temp_64),))  #542 (line in Coconut source)
                            _coconut_match_temp_65 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_64[0], _coconut_sentinel)  #542 (line in Coconut source)
                            if _coconut_match_temp_65 is not _coconut_sentinel:  #542 (line in Coconut source)
                                _coconut_match_set_name_at_nesting = _coconut_match_temp_65  #542 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #542 (line in Coconut source)
                        if _coconut_case_match_check_2:  #542 (line in Coconut source)
                            if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #542 (line in Coconut source)
                                at_nesting = _coconut_match_set_name_at_nesting  #542 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #542 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc, _push(item, at_nesting(i), rest), out)  #543 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #544 (line in Coconut source)
        if TYPE_CHECKING:  #544 (line in Coconut source)
            at_width = _coconut_sentinel  #544 (line in Coconut source)
        _coconut_match_temp_67 = _WithPageWidth  #544 (line in Coconut source)
        _coconut_match_temp_66 = _coconut.getattr(_coconut_match_temp_67, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_67, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_67)  #544 (line in Coconut source)
        _coconut_case_match_check_2 = True  #544 (line in Coconut source)
        if _coconut_case_match_check_2:  #544 (line in Coconut source)
            _coconut_case_match_check_2 = False  #544 (line in Coconut source)
            if not _coconut_case_match_check_2:  #544 (line in Coconut source)
                _coconut_match_set_name_at_width = _coconut_sentinel  #544 (line in Coconut source)
                if (_coconut_match_temp_66) and (_coconut.isinstance(_coconut_case_match_to_2, _WithPageWidth)) and (_coconut.len(_coconut_case_match_to_2) >= 1):  #544 (line in Coconut source)
                    _coconut_match_set_name_at_width = _coconut_case_match_to_2[0]  #544 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 1  #544 (line in Coconut source)
                    if _coconut_match_temp_68:  #544 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #544 (line in Coconut source)
                if _coconut_case_match_check_2:  #544 (line in Coconut source)
                    if _coconut_match_set_name_at_width is not _coconut_sentinel:  #544 (line in Coconut source)
                        at_width = _coconut_match_set_name_at_width  #544 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #544 (line in Coconut source)
                if (not _coconut_match_temp_66) and (_coconut.isinstance(_coconut_case_match_to_2, _WithPageWidth)):  #544 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #544 (line in Coconut source)
                if _coconut_case_match_check_2:  #544 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #544 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #544 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_sentinel  #544 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #544 (line in Coconut source)
                            _coconut_match_set_name_at_width = _coconut_case_match_to_2  #544 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #544 (line in Coconut source)
                        if _coconut_case_match_check_2:  #544 (line in Coconut source)
                            if _coconut_match_set_name_at_width is not _coconut_sentinel:  #544 (line in Coconut source)
                                at_width = _coconut_match_set_name_at_width  #544 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #544 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_sentinel  #544 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #544 (line in Coconut source)
                            _coconut_match_temp_69 = _coconut.getattr(_WithPageWidth, '__match_args__', ())  # type: _coconut.typing.Any  #544 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_69, _coconut.tuple):  #544 (line in Coconut source)
                                raise _coconut.TypeError("_WithPageWidth.__match_args__ must be a tuple")  #544 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_69) < 1:  #544 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_WithPageWidth' only supports %s)" % (_coconut.len(_coconut_match_temp_69),))  #544 (line in Coconut source)
                            _coconut_match_temp_70 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_69[0], _coconut_sentinel)  #544 (line in Coconut source)
                            if _coconut_match_temp_70 is not _coconut_sentinel:  #544 (line in Coconut source)
                                _coconut_match_set_name_at_width = _coconut_match_temp_70  #544 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #544 (line in Coconut source)
                        if _coconut_case_match_check_2:  #544 (line in Coconut source)
                            if _coconut_match_set_name_at_width is not _coconut_sentinel:  #544 (line in Coconut source)
                                at_width = _coconut_match_set_name_at_width  #544 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #544 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc, _push(item, at_width((Unbounded() if page is None else page)), rest), out)  #545 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #546 (line in Coconut source)
        if TYPE_CHECKING:  #546 (line in Coconut source)
            ann = _coconut_sentinel  #546 (line in Coconut source)
            annotated = _coconut_sentinel  #546 (line in Coconut source)
        _coconut_match_temp_72 = _Annotated  #546 (line in Coconut source)
        _coconut_match_temp_71 = _coconut.getattr(_coconut_match_temp_72, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_72, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_72)  #546 (line in Coconut source)
        _coconut_case_match_check_2 = True  #546 (line in Coconut source)
        if _coconut_case_match_check_2:  #546 (line in Coconut source)
            _coconut_case_match_check_2 = False  #546 (line in Coconut source)
            if not _coconut_case_match_check_2:  #546 (line in Coconut source)
                _coconut_match_set_name_ann = _coconut_sentinel  #546 (line in Coconut source)
                _coconut_match_set_name_annotated = _coconut_sentinel  #546 (line in Coconut source)
                if (_coconut_match_temp_71) and (_coconut.isinstance(_coconut_case_match_to_2, _Annotated)) and (_coconut.len(_coconut_case_match_to_2) >= 2):  #546 (line in Coconut source)
                    _coconut_match_set_name_ann = _coconut_case_match_to_2[0]  #546 (line in Coconut source)
                    _coconut_match_set_name_annotated = _coconut_case_match_to_2[1]  #546 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 2  #546 (line in Coconut source)
                    if _coconut_match_temp_73:  #546 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #546 (line in Coconut source)
                if _coconut_case_match_check_2:  #546 (line in Coconut source)
                    if _coconut_match_set_name_ann is not _coconut_sentinel:  #546 (line in Coconut source)
                        ann = _coconut_match_set_name_ann  #546 (line in Coconut source)
                    if _coconut_match_set_name_annotated is not _coconut_sentinel:  #546 (line in Coconut source)
                        annotated = _coconut_match_set_name_annotated  #546 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #546 (line in Coconut source)
                if (not _coconut_match_temp_71) and (_coconut.isinstance(_coconut_case_match_to_2, _Annotated)):  #546 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #546 (line in Coconut source)
                if _coconut_case_match_check_2:  #546 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #546 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #546 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #546 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Annotated' only supports 1)")  #546 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #546 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #546 (line in Coconut source)
                        _coconut_match_set_name_ann = _coconut_sentinel  #546 (line in Coconut source)
                        _coconut_match_set_name_annotated = _coconut_sentinel  #546 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #546 (line in Coconut source)
                            _coconut_match_temp_74 = _coconut.getattr(_Annotated, '__match_args__', ())  # type: _coconut.typing.Any  #546 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_74, _coconut.tuple):  #546 (line in Coconut source)
                                raise _coconut.TypeError("_Annotated.__match_args__ must be a tuple")  #546 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_74) < 2:  #546 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Annotated' only supports %s)" % (_coconut.len(_coconut_match_temp_74),))  #546 (line in Coconut source)
                            _coconut_match_temp_75 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_74[0], _coconut_sentinel)  #546 (line in Coconut source)
                            _coconut_match_temp_76 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_74[1], _coconut_sentinel)  #546 (line in Coconut source)
                            if (_coconut_match_temp_75 is not _coconut_sentinel) and (_coconut_match_temp_76 is not _coconut_sentinel):  #546 (line in Coconut source)
                                _coconut_match_set_name_ann = _coconut_match_temp_75  #546 (line in Coconut source)
                                _coconut_match_set_name_annotated = _coconut_match_temp_76  #546 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #546 (line in Coconut source)
                        if _coconut_case_match_check_2:  #546 (line in Coconut source)
                            if _coconut_match_set_name_ann is not _coconut_sentinel:  #546 (line in Coconut source)
                                ann = _coconut_match_set_name_ann  #546 (line in Coconut source)
                            if _coconut_match_set_name_annotated is not _coconut_sentinel:  #546 (line in Coconut source)
                                annotated = _coconut_match_set_name_annotated  #546 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #546 (line in Coconut source)
            _coconut_where_anns_0 = alter(ann)  #548 (line in Coconut source)
            return _best(page, nl, cc, _push(item, annotated, (_Undo(len(_coconut_where_anns_0)), rest)), reduce(lambda acc, a: (SAnnPush(a), acc), _coconut_where_anns_0, out))  #547 (line in Coconut source)

    if _coconut_case_match_check_2 is False:  #549 (line in Coconut source)
        if TYPE_CHECKING:  #549 (line in Coconut source)
            func = _coconut_sentinel  #549 (line in Coconut source)
            altered = _coconut_sentinel  #549 (line in Coconut source)
        _coconut_match_temp_78 = _Alter  #549 (line in Coconut source)
        _coconut_match_temp_77 = _coconut.getattr(_coconut_match_temp_78, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_78, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_78)  #549 (line in Coconut source)
        _coconut_case_match_check_2 = True  #549 (line in Coconut source)
        if _coconut_case_match_check_2:  #549 (line in Coconut source)
            _coconut_case_match_check_2 = False  #549 (line in Coconut source)
            if not _coconut_case_match_check_2:  #549 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #549 (line in Coconut source)
                _coconut_match_set_name_altered = _coconut_sentinel  #549 (line in Coconut source)
                if (_coconut_match_temp_77) and (_coconut.isinstance(_coconut_case_match_to_2, _Alter)) and (_coconut.len(_coconut_case_match_to_2) >= 2):  #549 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_case_match_to_2[0]  #549 (line in Coconut source)
                    _coconut_match_set_name_altered = _coconut_case_match_to_2[1]  #549 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut.len(_coconut_case_match_to_2) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {}) and _coconut_case_match_to_2[i] == _coconut.getattr(_coconut_case_match_to_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_2, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_2, "__match_args__") else _coconut.len(_coconut_case_match_to_2) == 2  #549 (line in Coconut source)
                    if _coconut_match_temp_79:  #549 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #549 (line in Coconut source)
                if _coconut_case_match_check_2:  #549 (line in Coconut source)
                    if _coconut_match_set_name_func is not _coconut_sentinel:  #549 (line in Coconut source)
                        func = _coconut_match_set_name_func  #549 (line in Coconut source)
                    if _coconut_match_set_name_altered is not _coconut_sentinel:  #549 (line in Coconut source)
                        altered = _coconut_match_set_name_altered  #549 (line in Coconut source)

            if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #549 (line in Coconut source)
                if (not _coconut_match_temp_77) and (_coconut.isinstance(_coconut_case_match_to_2, _Alter)):  #549 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #549 (line in Coconut source)
                if _coconut_case_match_check_2:  #549 (line in Coconut source)
                    _coconut_case_match_check_2 = False  #549 (line in Coconut source)
                    if not _coconut_case_match_check_2 and not TYPE_CHECKING:  #549 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #549 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alter' only supports 1)")  #549 (line in Coconut source)
                            _coconut_case_match_check_2 = True  #549 (line in Coconut source)

                    if not _coconut_case_match_check_2:  #549 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_sentinel  #549 (line in Coconut source)
                        _coconut_match_set_name_altered = _coconut_sentinel  #549 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_2) in _coconut_self_match_types:  #549 (line in Coconut source)
                            _coconut_match_temp_80 = _coconut.getattr(_Alter, '__match_args__', ())  # type: _coconut.typing.Any  #549 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_80, _coconut.tuple):  #549 (line in Coconut source)
                                raise _coconut.TypeError("_Alter.__match_args__ must be a tuple")  #549 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_80) < 2:  #549 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alter' only supports %s)" % (_coconut.len(_coconut_match_temp_80),))  #549 (line in Coconut source)
                            _coconut_match_temp_81 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_80[0], _coconut_sentinel)  #549 (line in Coconut source)
                            _coconut_match_temp_82 = _coconut.getattr(_coconut_case_match_to_2, _coconut_match_temp_80[1], _coconut_sentinel)  #549 (line in Coconut source)
                            if (_coconut_match_temp_81 is not _coconut_sentinel) and (_coconut_match_temp_82 is not _coconut_sentinel):  #549 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_81  #549 (line in Coconut source)
                                _coconut_match_set_name_altered = _coconut_match_temp_82  #549 (line in Coconut source)
                                _coconut_case_match_check_2 = True  #549 (line in Coconut source)
                        if _coconut_case_match_check_2:  #549 (line in Coconut source)
                            if _coconut_match_set_name_func is not _coconut_sentinel:  #549 (line in Coconut source)
                                func = _coconut_match_set_name_func  #549 (line in Coconut source)
                            if _coconut_match_set_name_altered is not _coconut_sentinel:  #549 (line in Coconut source)
                                altered = _coconut_match_set_name_altered  #549 (line in Coconut source)




        if _coconut_case_match_check_2 is True:  #549 (line in Coconut source)
            return _coconut_tail_call(_best, page, nl, cc, (_Item(i, flat, lambda a: [b for z in func(a) for b in alter(z)], altered), rest), out)  #550 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #553 (line in Coconut source)
        _coconut_case_match_check_2 = True  #553 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #553 (line in Coconut source)
            raise ValueError("layout: a document that cannot be flattened was laid out flat")  #554 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #525 (line in Coconut source)
        if TYPE_CHECKING:  #525 (line in Coconut source)
            _coconut.match_already_handled()  #525 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_item)  #556 (line in Coconut source)

def _choose(page: T.Optional[PageWidth], nl: int, cc: int, item: _Item, x: Doc, y: Doc, rest: T.Any) -> T.Any:  #557 (line in Coconut source)

    _coconut_where_flat_stack_0 = (_Item(item.indent, True, item.alter, x), rest)  #560 (line in Coconut source)


    return _coconut_where_flat_stack_0 if page is not None and _fits(page, _limit(page, nl), ((cc, _coconut_where_flat_stack_0), ())) else _push(item, y, rest)  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_choose)  # x flattened if it (and the rest of its line) fits, else y  #558 (line in Coconut source)

@_coconut_tco  #559 (line in Coconut source)
def _fits(page: PageWidth, limit: float, states: T.Any) -> bool:  #563 (line in Coconut source)
    """
    Whether one of the states, (column, stack), reaches the end of its line
    (or of the document) by the column limit. A choice in break mode adds
    both of its alternatives, the flat one first.
    """  #568 (line in Coconut source)
    while True:  #569 (line in Coconut source)
        if not states:  #569 (line in Coconut source)
            return False  #570 (line in Coconut source)
        (cc, stack), others = states  #571 (line in Coconut source)
        if cc > limit:  #572 (line in Coconut source)
            try:  #573 (line in Coconut source)
                _coconut_tre_check_0 = _fits is _coconut_recursive_func_54  #573 (line in Coconut source)
            except _coconut.NameError:  #573 (line in Coconut source)
                _coconut_tre_check_0 = False  #573 (line in Coconut source)
            if _coconut_tre_check_0:  #573 (line in Coconut source)
                (page, limit, states,) = (page, limit, others,)  #573 (line in Coconut source)
                continue  #573 (line in Coconut source)
            else:  #573 (line in Coconut source)
                return _coconut_tail_call(_fits, page, limit, others)  #573 (line in Coconut source)

        if not stack:  #574 (line in Coconut source)
            return True  #575 (line in Coconut source)
        top, rest = stack  #576 (line in Coconut source)
        if (isinstance)(top, _Undo):  #577 (line in Coconut source)
            try:  #578 (line in Coconut source)
                _coconut_tre_check_0 = _fits is _coconut_recursive_func_54  #578 (line in Coconut source)
            except _coconut.NameError:  #578 (line in Coconut source)
                _coconut_tre_check_0 = False  #578 (line in Coconut source)
            if _coconut_tre_check_0:  #578 (line in Coconut source)
                (page, limit, states,) = (page, limit, ((cc, rest), others),)  #578 (line in Coconut source)
                continue  #578 (line in Coconut source)
            else:  #578 (line in Coconut source)
                return _coconut_tail_call(_fits, page, limit, ((cc, rest), others))  #578 (line in Coconut source)

        return _coconut_tail_call(_fits_item, page, limit, cc, top, rest, others)  #579 (line in Coconut source)
        return None  #580 (line in Coconut source)


_coconut_recursive_func_54 = _fits  #580 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits)  #581 (line in Coconut source)

@_coconut_tco  #582 (line in Coconut source)
def _child(page: PageWidth, cc: int, item: _Item) -> T.Any:  #582 (line in Coconut source)
    _coconut_case_match_to_3 = item.doc  #582 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #584 (line in Coconut source)
    if TYPE_CHECKING:  #584 (line in Coconut source)
        default = _coconut_sentinel  #584 (line in Coconut source)
        flat_doc = _coconut_sentinel  #584 (line in Coconut source)
    _coconut_match_temp_84 = _FlatAlt  #584 (line in Coconut source)
    _coconut_match_temp_83 = _coconut.getattr(_coconut_match_temp_84, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_84)  #584 (line in Coconut source)
    _coconut_case_match_check_3 = True  #584 (line in Coconut source)
    if _coconut_case_match_check_3:  #584 (line in Coconut source)
        _coconut_case_match_check_3 = False  #584 (line in Coconut source)
        if not _coconut_case_match_check_3:  #584 (line in Coconut source)
            _coconut_match_set_name_default = _coconut_sentinel  #584 (line in Coconut source)
            _coconut_match_set_name_flat_doc = _coconut_sentinel  #584 (line in Coconut source)
            if (_coconut_match_temp_83) and (_coconut.isinstance(_coconut_case_match_to_3, _FlatAlt)) and (_coconut.len(_coconut_case_match_to_3) >= 2):  #584 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_case_match_to_3[0]  #584 (line in Coconut source)
                _coconut_match_set_name_flat_doc = _coconut_case_match_to_3[1]  #584 (line in Coconut source)
                _coconut_match_temp_85 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 2  #584 (line in Coconut source)
                if _coconut_match_temp_85:  #584 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #584 (line in Coconut source)
            if _coconut_case_match_check_3:  #584 (line in Coconut source)
                if _coconut_match_set_name_default is not _coconut_sentinel:  #584 (line in Coconut source)
                    default = _coconut_match_set_name_default  #584 (line in Coconut source)
                if _coconut_match_set_name_flat_doc is not _coconut_sentinel:  #584 (line in Coconut source)
                    flat_doc = _coconut_match_set_name_flat_doc  #584 (line in Coconut source)

        if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #584 (line in Coconut source)
            if (not _coconut_match_temp_83) and (_coconut.isinstance(_coconut_case_match_to_3, _FlatAlt)):  #584 (line in Coconut source)
                _coconut_case_match_check_3 = True  #584 (line in Coconut source)
            if _coconut_case_match_check_3:  #584 (line in Coconut source)
                _coconut_case_match_check_3 = False  #584 (line in Coconut source)
                if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #584 (line in Coconut source)
                    if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #584 (line in Coconut source)
                        raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FlatAlt' only supports 1)")  #584 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #584 (line in Coconut source)

                if not _coconut_case_match_check_3:  #584 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_sentinel  #584 (line in Coconut source)
                    _coconut_match_set_name_flat_doc = _coconut_sentinel  #584 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #584 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut.getattr(_FlatAlt, '__match_args__', ())  # type: _coconut.typing.Any  #584 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_86, _coconut.tuple):  #584 (line in Coconut source)
                            raise _coconut.TypeError("_FlatAlt.__match_args__ must be a tuple")  #584 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_86) < 2:  #584 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_FlatAlt' only supports %s)" % (_coconut.len(_coconut_match_temp_86),))  #584 (line in Coconut source)
                        _coconut_match_temp_87 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_86[0], _coconut_sentinel)  #584 (line in Coconut source)
                        _coconut_match_temp_88 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_86[1], _coconut_sentinel)  #584 (line in Coconut source)
                        if (_coconut_match_temp_87 is not _coconut_sentinel) and (_coconut_match_temp_88 is not _coconut_sentinel):  #584 (line in Coconut source)
                            _coconut_match_set_name_default = _coconut_match_temp_87  #584 (line in Coconut source)
                            _coconut_match_set_name_flat_doc = _coconut_match_temp_88  #584 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #584 (line in Coconut source)
                    if _coconut_case_match_check_3:  #584 (line in Coconut source)
                        if _coconut_match_set_name_default is not _coconut_sentinel:  #584 (line in Coconut source)
                            default = _coconut_match_set_name_default  #584 (line in Coconut source)
                        if _coconut_match_set_name_flat_doc is not _coconut_sentinel:  #584 (line in Coconut source)
                            flat_doc = _coconut_match_set_name_flat_doc  #584 (line in Coconut source)




    if _coconut_case_match_check_3 is True:  #584 (line in Coconut source)
        return flat_doc if item.flat else default  #585 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #586 (line in Coconut source)
        if TYPE_CHECKING:  #586 (line in Coconut source)
            nested = _coconut_sentinel  #586 (line in Coconut source)
        _coconut_match_temp_90 = _Nest  #586 (line in Coconut source)
        _coconut_match_temp_89 = _coconut.getattr(_coconut_match_temp_90, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_90, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_90)  #586 (line in Coconut source)
        _coconut_case_match_check_3 = True  #586 (line in Coconut source)
        if _coconut_case_match_check_3:  #586 (line in Coconut source)
            _coconut_case_match_check_3 = False  #586 (line in Coconut source)
            if not _coconut_case_match_check_3:  #586 (line in Coconut source)
                _coconut_match_set_name_nested = _coconut_sentinel  #586 (line in Coconut source)
                if (_coconut_match_temp_89) and (_coconut.isinstance(_coconut_case_match_to_3, _Nest)) and (_coconut.len(_coconut_case_match_to_3) >= 2):  #586 (line in Coconut source)
                    _coconut_match_set_name_nested = _coconut_case_match_to_3[1]  #586 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 2  #586 (line in Coconut source)
                    if _coconut_match_temp_91:  #586 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #586 (line in Coconut source)
                if _coconut_case_match_check_3:  #586 (line in Coconut source)
                    if _coconut_match_set_name_nested is not _coconut_sentinel:  #586 (line in Coconut source)
                        nested = _coconut_match_set_name_nested  #586 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #586 (line in Coconut source)
                if (not _coconut_match_temp_89) and (_coconut.isinstance(_coconut_case_match_to_3, _Nest)):  #586 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #586 (line in Coconut source)
                if _coconut_case_match_check_3:  #586 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #586 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #586 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #586 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports 1)")  #586 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #586 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #586 (line in Coconut source)
                        _coconut_match_set_name_nested = _coconut_sentinel  #586 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #586 (line in Coconut source)
                            _coconut_match_temp_92 = _coconut.getattr(_Nest, '__match_args__', ())  # type: _coconut.typing.Any  #586 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_92, _coconut.tuple):  #586 (line in Coconut source)
                                raise _coconut.TypeError("_Nest.__match_args__ must be a tuple")  #586 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_92) < 2:  #586 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports %s)" % (_coconut.len(_coconut_match_temp_92),))  #586 (line in Coconut source)
                            _coconut_match_temp_93 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_92[0], _coconut_sentinel)  #586 (line in Coconut source)
                            _coconut_match_temp_94 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_92[1], _coconut_sentinel)  #586 (line in Coconut source)
                            if (_coconut_match_temp_93 is not _coconut_sentinel) and (_coconut_match_temp_94 is not _coconut_sentinel):  #586 (line in Coconut source)
                                _coconut_match_set_name_nested = _coconut_match_temp_94  #586 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #586 (line in Coconut source)
                        if _coconut_case_match_check_3:  #586 (line in Coconut source)
                            if _coconut_match_set_name_nested is not _coconut_sentinel:  #586 (line in Coconut source)
                                nested = _coconut_match_set_name_nested  #586 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #586 (line in Coconut source)
            return nested  #587 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #588 (line in Coconut source)
        if TYPE_CHECKING:  #588 (line in Coconut source)
            at_column = _coconut_sentinel  #588 (line in Coconut source)
        _coconut_match_temp_96 = _Column  #588 (line in Coconut source)
        _coconut_match_temp_95 = _coconut.getattr(_coconut_match_temp_96, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_96, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_96)  #588 (line in Coconut source)
        _coconut_case_match_check_3 = True  #588 (line in Coconut source)
        if _coconut_case_match_check_3:  #588 (line in Coconut source)
            _coconut_case_match_check_3 = False  #588 (line in Coconut source)
            if not _coconut_case_match_check_3:  #588 (line in Coconut source)
                _coconut_match_set_name_at_column = _coconut_sentinel  #588 (line in Coconut source)
                if (_coconut_match_temp_95) and (_coconut.isinstance(_coconut_case_match_to_3, _Column)) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #588 (line in Coconut source)
                    _coconut_match_set_name_at_column = _coconut_case_match_to_3[0]  #588 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 1  #588 (line in Coconut source)
                    if _coconut_match_temp_97:  #588 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #588 (line in Coconut source)
                if _coconut_case_match_check_3:  #588 (line in Coconut source)
                    if _coconut_match_set_name_at_column is not _coconut_sentinel:  #588 (line in Coconut source)
                        at_column = _coconut_match_set_name_at_column  #588 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #588 (line in Coconut source)
                if (not _coconut_match_temp_95) and (_coconut.isinstance(_coconut_case_match_to_3, _Column)):  #588 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #588 (line in Coconut source)
                if _coconut_case_match_check_3:  #588 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #588 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #588 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_sentinel  #588 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #588 (line in Coconut source)
                            _coconut_match_set_name_at_column = _coconut_case_match_to_3  #588 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #588 (line in Coconut source)
                        if _coconut_case_match_check_3:  #588 (line in Coconut source)
                            if _coconut_match_set_name_at_column is not _coconut_sentinel:  #588 (line in Coconut source)
                                at_column = _coconut_match_set_name_at_column  #588 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #588 (line in Coconut source)
                        _coconut_match_set_name_at_column = _coconut_sentinel  #588 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #588 (line in Coconut source)
                            _coconut_match_temp_98 = _coconut.getattr(_Column, '__match_args__', ())  # type: _coconut.typing.Any  #588 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_98, _coconut.tuple):  #588 (line in Coconut source)
                                raise _coconut.TypeError("_Column.__match_args__ must be a tuple")  #588 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_98) < 1:  #588 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Column' only supports %s)" % (_coconut.len(_coconut_match_temp_98),))  #588 (line in Coconut source)
                            _coconut_match_temp_99 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_98[0], _coconut_sentinel)  #588 (line in Coconut source)
                            if _coconut_match_temp_99 is not _coconut_sentinel:  #588 (line in Coconut source)
                                _coconut_match_set_name_at_column = _coconut_match_temp_99  #588 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #588 (line in Coconut source)
                        if _coconut_case_match_check_3:  #588 (line in Coconut source)
                            if _coconut_match_set_name_at_column is not _coconut_sentinel:  #588 (line in Coconut source)
                                at_column = _coconut_match_set_name_at_column  #588 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #588 (line in Coconut source)
            return _coconut_tail_call(at_column, cc)  #589 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #590 (line in Coconut source)
        if TYPE_CHECKING:  #590 (line in Coconut source)
            at_nesting = _coconut_sentinel  #590 (line in Coconut source)
        _coconut_match_temp_101 = _Nesting  #590 (line in Coconut source)
        _coconut_match_temp_100 = _coconut.getattr(_coconut_match_temp_101, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_101, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_101)  #590 (line in Coconut source)
        _coconut_case_match_check_3 = True  #590 (line in Coconut source)
        if _coconut_case_match_check_3:  #590 (line in Coconut source)
            _coconut_case_match_check_3 = False  #590 (line in Coconut source)
            if not _coconut_case_match_check_3:  #590 (line in Coconut source)
                _coconut_match_set_name_at_nesting = _coconut_sentinel  #590 (line in Coconut source)
                if (_coconut_match_temp_100) and (_coconut.isinstance(_coconut_case_match_to_3, _Nesting)) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #590 (line in Coconut source)
                    _coconut_match_set_name_at_nesting = _coconut_case_match_to_3[0]  #590 (line in Coconut source)
                    _coconut_match_temp_102 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 1  #590 (line in Coconut source)
                    if _coconut_match_temp_102:  #590 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #590 (line in Coconut source)
                if _coconut_case_match_check_3:  #590 (line in Coconut source)
                    if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #590 (line in Coconut source)
                        at_nesting = _coconut_match_set_name_at_nesting  #590 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #590 (line in Coconut source)
                if (not _coconut_match_temp_100) and (_coconut.isinstance(_coconut_case_match_to_3, _Nesting)):  #590 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #590 (line in Coconut source)
                if _coconut_case_match_check_3:  #590 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #590 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #590 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_sentinel  #590 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #590 (line in Coconut source)
                            _coconut_match_set_name_at_nesting = _coconut_case_match_to_3  #590 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #590 (line in Coconut source)
                        if _coconut_case_match_check_3:  #590 (line in Coconut source)
                            if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #590 (line in Coconut source)
                                at_nesting = _coconut_match_set_name_at_nesting  #590 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #590 (line in Coconut source)
                        _coconut_match_set_name_at_nesting = _coconut_sentinel  #590 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #590 (line in Coconut source)
                            _coconut_match_temp_103 = _coconut.getattr(_Nesting, '__match_args__', ())  # type: _coconut.typing.Any  #590 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_103, _coconut.tuple):  #590 (line in Coconut source)
                                raise _coconut.TypeError("_Nesting.__match_args__ must be a tuple")  #590 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_103) < 1:  #590 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Nesting' only supports %s)" % (_coconut.len(_coconut_match_temp_103),))  #590 (line in Coconut source)
                            _coconut_match_temp_104 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_103[0], _coconut_sentinel)  #590 (line in Coconut source)
                            if _coconut_match_temp_104 is not _coconut_sentinel:  #590 (line in Coconut source)
                                _coconut_match_set_name_at_nesting = _coconut_match_temp_104  #590 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #590 (line in Coconut source)
                        if _coconut_case_match_check_3:  #590 (line in Coconut source)
                            if _coconut_match_set_name_at_nesting is not _coconut_sentinel:  #590 (line in Coconut source)
                                at_nesting = _coconut_match_set_name_at_nesting  #590 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #590 (line in Coconut source)
            return _coconut_tail_call(at_nesting, item.indent)  #591 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #592 (line in Coconut source)
        if TYPE_CHECKING:  #592 (line in Coconut source)
            at_width = _coconut_sentinel  #592 (line in Coconut source)
        _coconut_match_temp_106 = _WithPageWidth  #592 (line in Coconut source)
        _coconut_match_temp_105 = _coconut.getattr(_coconut_match_temp_106, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_106, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_106)  #592 (line in Coconut source)
        _coconut_case_match_check_3 = True  #592 (line in Coconut source)
        if _coconut_case_match_check_3:  #592 (line in Coconut source)
            _coconut_case_match_check_3 = False  #592 (line in Coconut source)
            if not _coconut_case_match_check_3:  #592 (line in Coconut source)
                _coconut_match_set_name_at_width = _coconut_sentinel  #592 (line in Coconut source)
                if (_coconut_match_temp_105) and (_coconut.isinstance(_coconut_case_match_to_3, _WithPageWidth)) and (_coconut.len(_coconut_case_match_to_3) >= 1):  #592 (line in Coconut source)
                    _coconut_match_set_name_at_width = _coconut_case_match_to_3[0]  #592 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 1  #592 (line in Coconut source)
                    if _coconut_match_temp_107:  #592 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #592 (line in Coconut source)
                if _coconut_case_match_check_3:  #592 (line in Coconut source)
                    if _coconut_match_set_name_at_width is not _coconut_sentinel:  #592 (line in Coconut source)
                        at_width = _coconut_match_set_name_at_width  #592 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #592 (line in Coconut source)
                if (not _coconut_match_temp_105) and (_coconut.isinstance(_coconut_case_match_to_3, _WithPageWidth)):  #592 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #592 (line in Coconut source)
                if _coconut_case_match_check_3:  #592 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #592 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #592 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_sentinel  #592 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #592 (line in Coconut source)
                            _coconut_match_set_name_at_width = _coconut_case_match_to_3  #592 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #592 (line in Coconut source)
                        if _coconut_case_match_check_3:  #592 (line in Coconut source)
                            if _coconut_match_set_name_at_width is not _coconut_sentinel:  #592 (line in Coconut source)
                                at_width = _coconut_match_set_name_at_width  #592 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #592 (line in Coconut source)
                        _coconut_match_set_name_at_width = _coconut_sentinel  #592 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #592 (line in Coconut source)
                            _coconut_match_temp_108 = _coconut.getattr(_WithPageWidth, '__match_args__', ())  # type: _coconut.typing.Any  #592 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_108, _coconut.tuple):  #592 (line in Coconut source)
                                raise _coconut.TypeError("_WithPageWidth.__match_args__ must be a tuple")  #592 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_108) < 1:  #592 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_WithPageWidth' only supports %s)" % (_coconut.len(_coconut_match_temp_108),))  #592 (line in Coconut source)
                            _coconut_match_temp_109 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_108[0], _coconut_sentinel)  #592 (line in Coconut source)
                            if _coconut_match_temp_109 is not _coconut_sentinel:  #592 (line in Coconut source)
                                _coconut_match_set_name_at_width = _coconut_match_temp_109  #592 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #592 (line in Coconut source)
                        if _coconut_case_match_check_3:  #592 (line in Coconut source)
                            if _coconut_match_set_name_at_width is not _coconut_sentinel:  #592 (line in Coconut source)
                                at_width = _coconut_match_set_name_at_width  #592 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #592 (line in Coconut source)
            return _coconut_tail_call(at_width, page)  #593 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #594 (line in Coconut source)
        if TYPE_CHECKING:  #594 (line in Coconut source)
            annotated = _coconut_sentinel  #594 (line in Coconut source)
        _coconut_match_temp_111 = _Annotated  #594 (line in Coconut source)
        _coconut_match_temp_110 = _coconut.getattr(_coconut_match_temp_111, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_111, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_111)  #594 (line in Coconut source)
        _coconut_case_match_check_3 = True  #594 (line in Coconut source)
        if _coconut_case_match_check_3:  #594 (line in Coconut source)
            _coconut_case_match_check_3 = False  #594 (line in Coconut source)
            if not _coconut_case_match_check_3:  #594 (line in Coconut source)
                _coconut_match_set_name_annotated = _coconut_sentinel  #594 (line in Coconut source)
                if (_coconut_match_temp_110) and (_coconut.isinstance(_coconut_case_match_to_3, _Annotated)) and (_coconut.len(_coconut_case_match_to_3) >= 2):  #594 (line in Coconut source)
                    _coconut_match_set_name_annotated = _coconut_case_match_to_3[1]  #594 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 2  #594 (line in Coconut source)
                    if _coconut_match_temp_112:  #594 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #594 (line in Coconut source)
                if _coconut_case_match_check_3:  #594 (line in Coconut source)
                    if _coconut_match_set_name_annotated is not _coconut_sentinel:  #594 (line in Coconut source)
                        annotated = _coconut_match_set_name_annotated  #594 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #594 (line in Coconut source)
                if (not _coconut_match_temp_110) and (_coconut.isinstance(_coconut_case_match_to_3, _Annotated)):  #594 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #594 (line in Coconut source)
                if _coconut_case_match_check_3:  #594 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #594 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #594 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #594 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Annotated' only supports 1)")  #594 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #594 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #594 (line in Coconut source)
                        _coconut_match_set_name_annotated = _coconut_sentinel  #594 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #594 (line in Coconut source)
                            _coconut_match_temp_113 = _coconut.getattr(_Annotated, '__match_args__', ())  # type: _coconut.typing.Any  #594 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_113, _coconut.tuple):  #594 (line in Coconut source)
                                raise _coconut.TypeError("_Annotated.__match_args__ must be a tuple")  #594 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_113) < 2:  #594 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Annotated' only supports %s)" % (_coconut.len(_coconut_match_temp_113),))  #594 (line in Coconut source)
                            _coconut_match_temp_114 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_113[0], _coconut_sentinel)  #594 (line in Coconut source)
                            _coconut_match_temp_115 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_113[1], _coconut_sentinel)  #594 (line in Coconut source)
                            if (_coconut_match_temp_114 is not _coconut_sentinel) and (_coconut_match_temp_115 is not _coconut_sentinel):  #594 (line in Coconut source)
                                _coconut_match_set_name_annotated = _coconut_match_temp_115  #594 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #594 (line in Coconut source)
                        if _coconut_case_match_check_3:  #594 (line in Coconut source)
                            if _coconut_match_set_name_annotated is not _coconut_sentinel:  #594 (line in Coconut source)
                                annotated = _coconut_match_set_name_annotated  #594 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #594 (line in Coconut source)
            return annotated  #595 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #596 (line in Coconut source)
        if TYPE_CHECKING:  #596 (line in Coconut source)
            altered = _coconut_sentinel  #596 (line in Coconut source)
        _coconut_match_temp_117 = _Alter  #596 (line in Coconut source)
        _coconut_match_temp_116 = _coconut.getattr(_coconut_match_temp_117, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_117, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_117)  #596 (line in Coconut source)
        _coconut_case_match_check_3 = True  #596 (line in Coconut source)
        if _coconut_case_match_check_3:  #596 (line in Coconut source)
            _coconut_case_match_check_3 = False  #596 (line in Coconut source)
            if not _coconut_case_match_check_3:  #596 (line in Coconut source)
                _coconut_match_set_name_altered = _coconut_sentinel  #596 (line in Coconut source)
                if (_coconut_match_temp_116) and (_coconut.isinstance(_coconut_case_match_to_3, _Alter)) and (_coconut.len(_coconut_case_match_to_3) >= 2):  #596 (line in Coconut source)
                    _coconut_match_set_name_altered = _coconut_case_match_to_3[1]  #596 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut.len(_coconut_case_match_to_3) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {}) and _coconut_case_match_to_3[i] == _coconut.getattr(_coconut_case_match_to_3, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_3, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_3, "__match_args__") else _coconut.len(_coconut_case_match_to_3) == 2  #596 (line in Coconut source)
                    if _coconut_match_temp_118:  #596 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #596 (line in Coconut source)
                if _coconut_case_match_check_3:  #596 (line in Coconut source)
                    if _coconut_match_set_name_altered is not _coconut_sentinel:  #596 (line in Coconut source)
                        altered = _coconut_match_set_name_altered  #596 (line in Coconut source)

            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #596 (line in Coconut source)
                if (not _coconut_match_temp_116) and (_coconut.isinstance(_coconut_case_match_to_3, _Alter)):  #596 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #596 (line in Coconut source)
                if _coconut_case_match_check_3:  #596 (line in Coconut source)
                    _coconut_case_match_check_3 = False  #596 (line in Coconut source)
                    if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #596 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #596 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alter' only supports 1)")  #596 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #596 (line in Coconut source)

                    if not _coconut_case_match_check_3:  #596 (line in Coconut source)
                        _coconut_match_set_name_altered = _coconut_sentinel  #596 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_3) in _coconut_self_match_types:  #596 (line in Coconut source)
                            _coconut_match_temp_119 = _coconut.getattr(_Alter, '__match_args__', ())  # type: _coconut.typing.Any  #596 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_119, _coconut.tuple):  #596 (line in Coconut source)
                                raise _coconut.TypeError("_Alter.__match_args__ must be a tuple")  #596 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_119) < 2:  #596 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Alter' only supports %s)" % (_coconut.len(_coconut_match_temp_119),))  #596 (line in Coconut source)
                            _coconut_match_temp_120 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_119[0], _coconut_sentinel)  #596 (line in Coconut source)
                            _coconut_match_temp_121 = _coconut.getattr(_coconut_case_match_to_3, _coconut_match_temp_119[1], _coconut_sentinel)  #596 (line in Coconut source)
                            if (_coconut_match_temp_120 is not _coconut_sentinel) and (_coconut_match_temp_121 is not _coconut_sentinel):  #596 (line in Coconut source)
                                _coconut_match_set_name_altered = _coconut_match_temp_121  #596 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #596 (line in Coconut source)
                        if _coconut_case_match_check_3:  #596 (line in Coconut source)
                            if _coconut_match_set_name_altered is not _coconut_sentinel:  #596 (line in Coconut source)
                                altered = _coconut_match_set_name_altered  #596 (line in Coconut source)




        if _coconut_case_match_check_3 is True:  #596 (line in Coconut source)
            return altered  #597 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #598 (line in Coconut source)
        _coconut_case_match_check_3 = True  #598 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #598 (line in Coconut source)
            return None  #599 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #582 (line in Coconut source)
        if TYPE_CHECKING:  #582 (line in Coconut source)
            _coconut.match_already_handled()  #582 (line in Coconut source)

    raise _coconut_MatchError('def _child(page: PageWidth, cc: int, item: _Item) -> T.Any = match item.doc:', _coconut_case_match_to_3)  #582 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_child)  #601 (line in Coconut source)

@_coconut_tco  #602 (line in Coconut source)
def _fits_item(page: PageWidth, limit: float, cc: int, item: _Item, rest: T.Any, others: T.Any) -> bool:  #602 (line in Coconut source)
    i, flat, _, doc = item  #603 (line in Coconut source)
    next_doc: T.Any = _child(page, cc, item)  #604 (line in Coconut source)
    _coconut_case_match_to_4 = doc  #605 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #606 (line in Coconut source)
    if TYPE_CHECKING:  #606 (line in Coconut source)
        t = _coconut_sentinel  #606 (line in Coconut source)
    _coconut_match_temp_123 = _Text  #606 (line in Coconut source)
    _coconut_match_temp_122 = _coconut.getattr(_coconut_match_temp_123, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_123, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_123)  #606 (line in Coconut source)
    _coconut_case_match_check_4 = True  #606 (line in Coconut source)
    if _coconut_case_match_check_4:  #606 (line in Coconut source)
        _coconut_case_match_check_4 = False  #606 (line in Coconut source)
        if not _coconut_case_match_check_4:  #606 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #606 (line in Coconut source)
            if (_coconut_match_temp_122) and (_coconut.isinstance(_coconut_case_match_to_4, _Text)) and (_coconut.len(_coconut_case_match_to_4) >= 1):  #606 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_case_match_to_4[0]  #606 (line in Coconut source)
                _coconut_match_temp_124 = _coconut.len(_coconut_case_match_to_4) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_case_match_to_4[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_case_match_to_4) == 1  #606 (line in Coconut source)
                if _coconut_match_temp_124:  #606 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #606 (line in Coconut source)
            if _coconut_case_match_check_4:  #606 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #606 (line in Coconut source)
                    t = _coconut_match_set_name_t  #606 (line in Coconut source)

        if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #606 (line in Coconut source)
            if (not _coconut_match_temp_122) and (_coconut.isinstance(_coconut_case_match_to_4, _Text)):  #606 (line in Coconut source)
                _coconut_case_match_check_4 = True  #606 (line in Coconut source)
            if _coconut_case_match_check_4:  #606 (line in Coconut source)
                _coconut_case_match_check_4 = False  #606 (line in Coconut source)
                if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #606 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #606 (line in Coconut source)
                    if _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #606 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_case_match_to_4  #606 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #606 (line in Coconut source)
                    if _coconut_case_match_check_4:  #606 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #606 (line in Coconut source)
                            t = _coconut_match_set_name_t  #606 (line in Coconut source)

                if not _coconut_case_match_check_4:  #606 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #606 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #606 (line in Coconut source)
                        _coconut_match_temp_125 = _coconut.getattr(_Text, '__match_args__', ())  # type: _coconut.typing.Any  #606 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_125, _coconut.tuple):  #606 (line in Coconut source)
                            raise _coconut.TypeError("_Text.__match_args__ must be a tuple")  #606 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_125) < 1:  #606 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; '_Text' only supports %s)" % (_coconut.len(_coconut_match_temp_125),))  #606 (line in Coconut source)
                        _coconut_match_temp_126 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_125[0], _coconut_sentinel)  #606 (line in Coconut source)
                        if _coconut_match_temp_126 is not _coconut_sentinel:  #606 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_126  #606 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #606 (line in Coconut source)
                    if _coconut_case_match_check_4:  #606 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #606 (line in Coconut source)
                            t = _coconut_match_set_name_t  #606 (line in Coconut source)




    if _coconut_case_match_check_4 is True:  #606 (line in Coconut source)
        return _coconut_tail_call(_fits, page, limit, ((cc + len(t), rest), others))  #607 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #608 (line in Coconut source)
        _coconut_match_temp_128 = _Line  #608 (line in Coconut source)
        _coconut_match_temp_127 = _coconut.getattr(_coconut_match_temp_128, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_128, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_128)  #608 (line in Coconut source)
        _coconut_case_match_check_4 = True  #608 (line in Coconut source)
        if _coconut_case_match_check_4:  #608 (line in Coconut source)
            _coconut_case_match_check_4 = False  #608 (line in Coconut source)
            if not _coconut_case_match_check_4:  #608 (line in Coconut source)
                if (_coconut_match_temp_127) and (_coconut.isinstance(_coconut_case_match_to_4, _Line)):  #608 (line in Coconut source)
                    _coconut_match_temp_129 = _coconut.len(_coconut_case_match_to_4) <= _coconut.max(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_case_match_to_4[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_case_match_to_4) == 0  #608 (line in Coconut source)
                    if _coconut_match_temp_129:  #608 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #608 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #608 (line in Coconut source)
                if (not _coconut_match_temp_127) and (_coconut.isinstance(_coconut_case_match_to_4, _Line)):  #608 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #608 (line in Coconut source)
                if _coconut_case_match_check_4:  #608 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #608 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #608 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #608 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #608 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #608 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #608 (line in Coconut source)
                            _coconut_match_temp_130 = _coconut.getattr(_Line, '__match_args__', ())  # type: _coconut.typing.Any  #608 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_130, _coconut.tuple):  #608 (line in Coconut source)
                                raise _coconut.TypeError("_Line.__match_args__ must be a tuple")  #608 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_130) < 0:  #608 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_Line' only supports %s)" % (_coconut.len(_coconut_match_temp_130),))  #608 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #608 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #608 (line in Coconut source)
            return not flat or _fits(page, limit, others)  #609 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #610 (line in Coconut source)
        _coconut_match_temp_132 = _Fail  #610 (line in Coconut source)
        _coconut_match_temp_131 = _coconut.getattr(_coconut_match_temp_132, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_132, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_132)  #610 (line in Coconut source)
        _coconut_case_match_check_4 = True  #610 (line in Coconut source)
        if _coconut_case_match_check_4:  #610 (line in Coconut source)
            _coconut_case_match_check_4 = False  #610 (line in Coconut source)
            if not _coconut_case_match_check_4:  #610 (line in Coconut source)
                if (_coconut_match_temp_131) and (_coconut.isinstance(_coconut_case_match_to_4, _Fail)):  #610 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut.len(_coconut_case_match_to_4) <= _coconut.max(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_case_match_to_4[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_case_match_to_4) == 0  #610 (line in Coconut source)
                    if _coconut_match_temp_133:  #610 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #610 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #610 (line in Coconut source)
                if (not _coconut_match_temp_131) and (_coconut.isinstance(_coconut_case_match_to_4, _Fail)):  #610 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #610 (line in Coconut source)
                if _coconut_case_match_check_4:  #610 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #610 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #610 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #610 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #610 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #610 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #610 (line in Coconut source)
                            _coconut_match_temp_134 = _coconut.getattr(_Fail, '__match_args__', ())  # type: _coconut.typing.Any  #610 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_134, _coconut.tuple):  #610 (line in Coconut source)
                                raise _coconut.TypeError("_Fail.__match_args__ must be a tuple")  #610 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_134) < 0:  #610 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 0; '_Fail' only supports %s)" % (_coconut.len(_coconut_match_temp_134),))  #610 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #610 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #610 (line in Coconut source)
            return _coconut_tail_call(_fits, page, limit, others)  #611 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #612 (line in Coconut source)
        if TYPE_CHECKING:  #612 (line in Coconut source)
            left = _coconut_sentinel  #612 (line in Coconut source)
            right = _coconut_sentinel  #612 (line in Coconut source)
        _coconut_match_temp_136 = _Cat  #612 (line in Coconut source)
        _coconut_match_temp_135 = _coconut.getattr(_coconut_match_temp_136, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_136, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_136)  #612 (line in Coconut source)
        _coconut_case_match_check_4 = True  #612 (line in Coconut source)
        if _coconut_case_match_check_4:  #612 (line in Coconut source)
            _coconut_case_match_check_4 = False  #612 (line in Coconut source)
            if not _coconut_case_match_check_4:  #612 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #612 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #612 (line in Coconut source)
                if (_coconut_match_temp_135) and (_coconut.isinstance(_coconut_case_match_to_4, _Cat)) and (_coconut.len(_coconut_case_match_to_4) >= 2):  #612 (line in Coconut source)
                    _coconut_match_set_name_left = _coconut_case_match_to_4[0]  #612 (line in Coconut source)
                    _coconut_match_set_name_right = _coconut_case_match_to_4[1]  #612 (line in Coconut source)
                    _coconut_match_temp_137 = _coconut.len(_coconut_case_match_to_4) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_case_match_to_4[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_case_match_to_4) == 2  #612 (line in Coconut source)
                    if _coconut_match_temp_137:  #612 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #612 (line in Coconut source)
                if _coconut_case_match_check_4:  #612 (line in Coconut source)
                    if _coconut_match_set_name_left is not _coconut_sentinel:  #612 (line in Coconut source)
                        left = _coconut_match_set_name_left  #612 (line in Coconut source)
                    if _coconut_match_set_name_right is not _coconut_sentinel:  #612 (line in Coconut source)
                        right = _coconut_match_set_name_right  #612 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #612 (line in Coconut source)
                if (not _coconut_match_temp_135) and (_coconut.isinstance(_coconut_case_match_to_4, _Cat)):  #612 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #612 (line in Coconut source)
                if _coconut_case_match_check_4:  #612 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #612 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #612 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #612 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Cat' only supports 1)")  #612 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #612 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #612 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_sentinel  #612 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_sentinel  #612 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #612 (line in Coconut source)
                            _coconut_match_temp_138 = _coconut.getattr(_Cat, '__match_args__', ())  # type: _coconut.typing.Any  #612 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_138, _coconut.tuple):  #612 (line in Coconut source)
                                raise _coconut.TypeError("_Cat.__match_args__ must be a tuple")  #612 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_138) < 2:  #612 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Cat' only supports %s)" % (_coconut.len(_coconut_match_temp_138),))  #612 (line in Coconut source)
                            _coconut_match_temp_139 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_138[0], _coconut_sentinel)  #612 (line in Coconut source)
                            _coconut_match_temp_140 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_138[1], _coconut_sentinel)  #612 (line in Coconut source)
                            if (_coconut_match_temp_139 is not _coconut_sentinel) and (_coconut_match_temp_140 is not _coconut_sentinel):  #612 (line in Coconut source)
                                _coconut_match_set_name_left = _coconut_match_temp_139  #612 (line in Coconut source)
                                _coconut_match_set_name_right = _coconut_match_temp_140  #612 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #612 (line in Coconut source)
                        if _coconut_case_match_check_4:  #612 (line in Coconut source)
                            if _coconut_match_set_name_left is not _coconut_sentinel:  #612 (line in Coconut source)
                                left = _coconut_match_set_name_left  #612 (line in Coconut source)
                            if _coconut_match_set_name_right is not _coconut_sentinel:  #612 (line in Coconut source)
                                right = _coconut_match_set_name_right  #612 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #612 (line in Coconut source)
            return _coconut_tail_call(_fits, page, limit, ((cc, _push(item, left, _push(item, right, rest))), others))  #613 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #614 (line in Coconut source)
        if TYPE_CHECKING:  #614 (line in Coconut source)
            j = _coconut_sentinel  #614 (line in Coconut source)
        _coconut_match_temp_142 = _Nest  #614 (line in Coconut source)
        _coconut_match_temp_141 = _coconut.getattr(_coconut_match_temp_142, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_142, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_142)  #614 (line in Coconut source)
        _coconut_case_match_check_4 = True  #614 (line in Coconut source)
        if _coconut_case_match_check_4:  #614 (line in Coconut source)
            _coconut_case_match_check_4 = False  #614 (line in Coconut source)
            if not _coconut_case_match_check_4:  #614 (line in Coconut source)
                _coconut_match_set_name_j = _coconut_sentinel  #614 (line in Coconut source)
                if (_coconut_match_temp_141) and (_coconut.isinstance(_coconut_case_match_to_4, _Nest)) and (_coconut.len(_coconut_case_match_to_4) >= 2):  #614 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_case_match_to_4[0]  #614 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut.len(_coconut_case_match_to_4) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_case_match_to_4[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_case_match_to_4) == 2  #614 (line in Coconut source)
                    if _coconut_match_temp_143:  #614 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #614 (line in Coconut source)
                if _coconut_case_match_check_4:  #614 (line in Coconut source)
                    if _coconut_match_set_name_j is not _coconut_sentinel:  #614 (line in Coconut source)
                        j = _coconut_match_set_name_j  #614 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #614 (line in Coconut source)
                if (not _coconut_match_temp_141) and (_coconut.isinstance(_coconut_case_match_to_4, _Nest)):  #614 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #614 (line in Coconut source)
                if _coconut_case_match_check_4:  #614 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #614 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #614 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #614 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports 1)")  #614 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #614 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #614 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_sentinel  #614 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #614 (line in Coconut source)
                            _coconut_match_temp_144 = _coconut.getattr(_Nest, '__match_args__', ())  # type: _coconut.typing.Any  #614 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_144, _coconut.tuple):  #614 (line in Coconut source)
                                raise _coconut.TypeError("_Nest.__match_args__ must be a tuple")  #614 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_144) < 2:  #614 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Nest' only supports %s)" % (_coconut.len(_coconut_match_temp_144),))  #614 (line in Coconut source)
                            _coconut_match_temp_145 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_144[0], _coconut_sentinel)  #614 (line in Coconut source)
                            _coconut_match_temp_146 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_144[1], _coconut_sentinel)  #614 (line in Coconut source)
                            if (_coconut_match_temp_145 is not _coconut_sentinel) and (_coconut_match_temp_146 is not _coconut_sentinel):  #614 (line in Coconut source)
                                _coconut_match_set_name_j = _coconut_match_temp_145  #614 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #614 (line in Coconut source)
                        if _coconut_case_match_check_4:  #614 (line in Coconut source)
                            if _coconut_match_set_name_j is not _coconut_sentinel:  #614 (line in Coconut source)
                                j = _coconut_match_set_name_j  #614 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #614 (line in Coconut source)
            return _coconut_tail_call(_fits, page, limit, ((cc, (item._replace(indent=i + j, doc=next_doc), rest)), others))  #615 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #616 (line in Coconut source)
        if TYPE_CHECKING:  #616 (line in Coconut source)
            x = _coconut_sentinel  #616 (line in Coconut source)
            y = _coconut_sentinel  #616 (line in Coconut source)
        _coconut_match_temp_148 = _Union  #616 (line in Coconut source)
        _coconut_match_temp_147 = _coconut.getattr(_coconut_match_temp_148, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_148, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_148)  #616 (line in Coconut source)
        _coconut_case_match_check_4 = True  #616 (line in Coconut source)
        if _coconut_case_match_check_4:  #616 (line in Coconut source)
            _coconut_case_match_check_4 = False  #616 (line in Coconut source)
            if not _coconut_case_match_check_4:  #616 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #616 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #616 (line in Coconut source)
                if (_coconut_match_temp_147) and (_coconut.isinstance(_coconut_case_match_to_4, _Union)) and (_coconut.len(_coconut_case_match_to_4) >= 2):  #616 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_case_match_to_4[0]  #616 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_case_match_to_4[1]  #616 (line in Coconut source)
                    _coconut_match_temp_149 = _coconut.len(_coconut_case_match_to_4) <= _coconut.max(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {}) and _coconut_case_match_to_4[i] == _coconut.getattr(_coconut_case_match_to_4, "_coconut_data_defaults", {})[i] for i in _coconut.range(2, _coconut.len(_coconut.getattr(_coconut_case_match_to_4, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_4, "__match_args__") else _coconut.len(_coconut_case_match_to_4) == 2  #616 (line in Coconut source)
                    if _coconut_match_temp_149:  #616 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #616 (line in Coconut source)
                if _coconut_case_match_check_4:  #616 (line in Coconut source)
                    if _coconut_match_set_name_x is not _coconut_sentinel:  #616 (line in Coconut source)
                        x = _coconut_match_set_name_x  #616 (line in Coconut source)
                    if _coconut_match_set_name_y is not _coconut_sentinel:  #616 (line in Coconut source)
                        y = _coconut_match_set_name_y  #616 (line in Coconut source)

            if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #616 (line in Coconut source)
                if (not _coconut_match_temp_147) and (_coconut.isinstance(_coconut_case_match_to_4, _Union)):  #616 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #616 (line in Coconut source)
                if _coconut_case_match_check_4:  #616 (line in Coconut source)
                    _coconut_case_match_check_4 = False  #616 (line in Coconut source)
                    if not _coconut_case_match_check_4 and not TYPE_CHECKING:  #616 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #616 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Union' only supports 1)")  #616 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #616 (line in Coconut source)

                    if not _coconut_case_match_check_4:  #616 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #616 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #616 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_4) in _coconut_self_match_types:  #616 (line in Coconut source)
                            _coconut_match_temp_150 = _coconut.getattr(_Union, '__match_args__', ())  # type: _coconut.typing.Any  #616 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_150, _coconut.tuple):  #616 (line in Coconut source)
                                raise _coconut.TypeError("_Union.__match_args__ must be a tuple")  #616 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_150) < 2:  #616 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 2; '_Union' only supports %s)" % (_coconut.len(_coconut_match_temp_150),))  #616 (line in Coconut source)
                            _coconut_match_temp_151 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_150[0], _coconut_sentinel)  #616 (line in Coconut source)
                            _coconut_match_temp_152 = _coconut.getattr(_coconut_case_match_to_4, _coconut_match_temp_150[1], _coconut_sentinel)  #616 (line in Coconut source)
                            if (_coconut_match_temp_151 is not _coconut_sentinel) and (_coconut_match_temp_152 is not _coconut_sentinel):  #616 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_151  #616 (line in Coconut source)
                                _coconut_match_set_name_y = _coconut_match_temp_152  #616 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #616 (line in Coconut source)
                        if _coconut_case_match_check_4:  #616 (line in Coconut source)
                            if _coconut_match_set_name_x is not _coconut_sentinel:  #616 (line in Coconut source)
                                x = _coconut_match_set_name_x  #616 (line in Coconut source)
                            if _coconut_match_set_name_y is not _coconut_sentinel:  #616 (line in Coconut source)
                                y = _coconut_match_set_name_y  #616 (line in Coconut source)




        if _coconut_case_match_check_4 is True:  #616 (line in Coconut source)
            return _coconut_tail_call(_fits, page, limit, ((cc, (item._replace(flat=True, doc=x), rest)), others if flat else ((cc, _push(item, y, rest)), others)))  #617 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #625 (line in Coconut source)
        _coconut_case_match_check_4 = True  #625 (line in Coconut source)
        if _coconut_case_match_check_4 and not (next_doc is not None):  #625 (line in Coconut source)
            _coconut_case_match_check_4 = False  #625 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #625 (line in Coconut source)
            return _coconut_tail_call(_fits, page, limit, ((cc, _push(item, next_doc, rest)), others))  #626 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #627 (line in Coconut source)
        _coconut_case_match_check_4 = True  #627 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #627 (line in Coconut source)
            return _coconut_tail_call(_fits, page, limit, ((cc, rest), others))  #628 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #605 (line in Coconut source)
        if TYPE_CHECKING:  #605 (line in Coconut source)
            _coconut.match_already_handled()  #605 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits_item)  #630 (line in Coconut source)

def _fix_trailing(out: T.Any) -> SimpleDocStream:  #631 (line in Coconut source)

    _coconut_where_elems_0 = ((tuple)((map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, (iterate)(_coconut.operator.itemgetter((1)), out)))))[::-1]  #637 (line in Coconut source)


    return tuple((SLine(0) if (isinstance)(x, SLine) and (after is None or (isinstance)(after, SLine)) else x for x, after in zip(_coconut_where_elems_0, _coconut_where_elems_0[1:] + (None,))))  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fix_trailing)  # out as a tuple in order, dropping the indentation of empty lines  #632 (line in Coconut source)

@_coconut_tco  #633 (line in Coconut source)
def layoutPretty(options: LayoutOptions, doc: T.Any) -> SimpleDocStream:  #640 (line in Coconut source)
    """
    layoutPretty :: LayoutOptions -> Doc ann -> SimpleDocStream ann
    -- a group goes on one line if it, and the rest of the line after it,
    --  fits in the page width (and the ribbon: lineLength * ribbonFraction
    --  non-indentation characters)
    """  #646 (line in Coconut source)
    return _coconut_tail_call(_layout, options.layoutPageWidth, _doc(doc))  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutPretty)  #649 (line in Coconut source)

layoutSmart = layoutPretty  #650 (line in Coconut source)


@_coconut_tco  #653 (line in Coconut source)
def layoutCompact(doc: T.Any) -> SimpleDocStream:  #653 (line in Coconut source)
    """
    layoutCompact :: Doc ann -> SimpleDocStream ann
    -- every group broken and no indentation: fast, for output read by programs
    """  #657 (line in Coconut source)
    return _coconut_tail_call(_layout, None, _doc(doc))  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(layoutCompact)  #660 (line in Coconut source)

def _render(x: SimpleDoc) -> str:  #661 (line in Coconut source)
    _coconut_case_match_to_5 = x  #662 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #663 (line in Coconut source)
    if TYPE_CHECKING:  #663 (line in Coconut source)
        t = _coconut_sentinel  #663 (line in Coconut source)
    _coconut_match_temp_154 = SText  #663 (line in Coconut source)
    _coconut_match_temp_153 = _coconut.getattr(_coconut_match_temp_154, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_154, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_154)  #663 (line in Coconut source)
    _coconut_case_match_check_5 = True  #663 (line in Coconut source)
    if _coconut_case_match_check_5:  #663 (line in Coconut source)
        _coconut_case_match_check_5 = False  #663 (line in Coconut source)
        if not _coconut_case_match_check_5:  #663 (line in Coconut source)
            _coconut_match_set_name_t = _coconut_sentinel  #663 (line in Coconut source)
            if (_coconut_match_temp_153) and (_coconut.isinstance(_coconut_case_match_to_5, SText)) and (_coconut.len(_coconut_case_match_to_5) >= 1):  #663 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_case_match_to_5[0]  #663 (line in Coconut source)
                _coconut_match_temp_155 = _coconut.len(_coconut_case_match_to_5) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {}) and _coconut_case_match_to_5[i] == _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_5, "__match_args__") else _coconut.len(_coconut_case_match_to_5) == 1  #663 (line in Coconut source)
                if _coconut_match_temp_155:  #663 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #663 (line in Coconut source)
            if _coconut_case_match_check_5:  #663 (line in Coconut source)
                if _coconut_match_set_name_t is not _coconut_sentinel:  #663 (line in Coconut source)
                    t = _coconut_match_set_name_t  #663 (line in Coconut source)

        if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #663 (line in Coconut source)
            if (not _coconut_match_temp_153) and (_coconut.isinstance(_coconut_case_match_to_5, SText)):  #663 (line in Coconut source)
                _coconut_case_match_check_5 = True  #663 (line in Coconut source)
            if _coconut_case_match_check_5:  #663 (line in Coconut source)
                _coconut_case_match_check_5 = False  #663 (line in Coconut source)
                if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #663 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #663 (line in Coconut source)
                    if _coconut_type(_coconut_case_match_to_5) in _coconut_self_match_types:  #663 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_case_match_to_5  #663 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #663 (line in Coconut source)
                    if _coconut_case_match_check_5:  #663 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #663 (line in Coconut source)
                            t = _coconut_match_set_name_t  #663 (line in Coconut source)

                if not _coconut_case_match_check_5:  #663 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_sentinel  #663 (line in Coconut source)
                    if not _coconut_type(_coconut_case_match_to_5) in _coconut_self_match_types:  #663 (line in Coconut source)
                        _coconut_match_temp_156 = _coconut.getattr(SText, '__match_args__', ())  # type: _coconut.typing.Any  #663 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_156, _coconut.tuple):  #663 (line in Coconut source)
                            raise _coconut.TypeError("SText.__match_args__ must be a tuple")  #663 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_156) < 1:  #663 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'SText' only supports %s)" % (_coconut.len(_coconut_match_temp_156),))  #663 (line in Coconut source)
                        _coconut_match_temp_157 = _coconut.getattr(_coconut_case_match_to_5, _coconut_match_temp_156[0], _coconut_sentinel)  #663 (line in Coconut source)
                        if _coconut_match_temp_157 is not _coconut_sentinel:  #663 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_157  #663 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #663 (line in Coconut source)
                    if _coconut_case_match_check_5:  #663 (line in Coconut source)
                        if _coconut_match_set_name_t is not _coconut_sentinel:  #663 (line in Coconut source)
                            t = _coconut_match_set_name_t  #663 (line in Coconut source)




    if _coconut_case_match_check_5 is True:  #663 (line in Coconut source)
        return t  #664 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #665 (line in Coconut source)
        if TYPE_CHECKING:  #665 (line in Coconut source)
            i = _coconut_sentinel  #665 (line in Coconut source)
        _coconut_match_temp_159 = SLine  #665 (line in Coconut source)
        _coconut_match_temp_158 = _coconut.getattr(_coconut_match_temp_159, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_159, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_159)  #665 (line in Coconut source)
        _coconut_case_match_check_5 = True  #665 (line in Coconut source)
        if _coconut_case_match_check_5:  #665 (line in Coconut source)
            _coconut_case_match_check_5 = False  #665 (line in Coconut source)
            if not _coconut_case_match_check_5:  #665 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #665 (line in Coconut source)
                if (_coconut_match_temp_158) and (_coconut.isinstance(_coconut_case_match_to_5, SLine)) and (_coconut.len(_coconut_case_match_to_5) >= 1):  #665 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_case_match_to_5[0]  #665 (line in Coconut source)
                    _coconut_match_temp_160 = _coconut.len(_coconut_case_match_to_5) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {}) and _coconut_case_match_to_5[i] == _coconut.getattr(_coconut_case_match_to_5, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_case_match_to_5, "__match_args__")))) if _coconut.hasattr(_coconut_case_match_to_5, "__match_args__") else _coconut.len(_coconut_case_match_to_5) == 1  #665 (line in Coconut source)
                    if _coconut_match_temp_160:  #665 (line in Coconut source)
                        _coconut_case_match_check_5 = True  #665 (line in Coconut source)
                if _coconut_case_match_check_5:  #665 (line in Coconut source)
                    if _coconut_match_set_name_i is not _coconut_sentinel:  #665 (line in Coconut source)
                        i = _coconut_match_set_name_i  #665 (line in Coconut source)

            if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #665 (line in Coconut source)
                if (not _coconut_match_temp_158) and (_coconut.isinstance(_coconut_case_match_to_5, SLine)):  #665 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #665 (line in Coconut source)
                if _coconut_case_match_check_5:  #665 (line in Coconut source)
                    _coconut_case_match_check_5 = False  #665 (line in Coconut source)
                    if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #665 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_sentinel  #665 (line in Coconut source)
                        if _coconut_type(_coconut_case_match_to_5) in _coconut_self_match_types:  #665 (line in Coconut source)
                            _coconut_match_set_name_i = _coconut_case_match_to_5  #665 (line in Coconut source)
                            _coconut_case_match_check_5 = True  #665 (line in Coconut source)
                        if _coconut_case_match_check_5:  #665 (line in Coconut source)
                            if _coconut_match_set_name_i is not _coconut_sentinel:  #665 (line in Coconut source)
                                i = _coconut_match_set_name_i  #665 (line in Coconut source)

                    if not _coconut_case_match_check_5:  #665 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_sentinel  #665 (line in Coconut source)
                        if not _coconut_type(_coconut_case_match_to_5) in _coconut_self_match_types:  #665 (line in Coconut source)
                            _coconut_match_temp_161 = _coconut.getattr(SLine, '__match_args__', ())  # type: _coconut.typing.Any  #665 (line in Coconut source)
                            if not _coconut.isinstance(_coconut_match_temp_161, _coconut.tuple):  #665 (line in Coconut source)
                                raise _coconut.TypeError("SLine.__match_args__ must be a tuple")  #665 (line in Coconut source)
                            if _coconut.len(_coconut_match_temp_161) < 1:  #665 (line in Coconut source)
                                raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'SLine' only supports %s)" % (_coconut.len(_coconut_match_temp_161),))  #665 (line in Coconut source)
                            _coconut_match_temp_162 = _coconut.getattr(_coconut_case_match_to_5, _coconut_match_temp_161[0], _coconut_sentinel)  #665 (line in Coconut source)
                            if _coconut_match_temp_162 is not _coconut_sentinel:  #665 (line in Coconut source)
                                _coconut_match_set_name_i = _coconut_match_temp_162  #665 (line in Coconut source)
                                _coconut_case_match_check_5 = True  #665 (line in Coconut source)
                        if _coconut_case_match_check_5:  #665 (line in Coconut source)
                            if _coconut_match_set_name_i is not _coconut_sentinel:  #665 (line in Coconut source)
                                i = _coconut_match_set_name_i  #665 (line in Coconut source)




        if _coconut_case_match_check_5 is True:  #665 (line in Coconut source)
            return "\n" + " " * i  #666 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #667 (line in Coconut source)
        _coconut_case_match_check_5 = True  #667 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #667 (line in Coconut source)
            return ""  #668 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #662 (line in Coconut source)
        if TYPE_CHECKING:  #662 (line in Coconut source)
            _coconut.match_already_handled()  #662 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render)  #670 (line in Coconut source)

@_coconut_tco  #671 (line in Coconut source)
def renderString(stream: SimpleDocStream) -> str:  #671 (line in Coconut source)
    """
    renderString :: SimpleDocStream ann -> String
    -- (Prettyprinter.Render.String) annotations are dropped
    """  #675 (line in Coconut source)
    return _coconut_tail_call(("".join), (map)(_render, stream))  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderString)  #682 (line in Coconut source)

renderStrict = renderString  #683 (line in Coconut source)


@_coconut_tco  #686 (line in Coconut source)
def putDoc(doc: T.Any) -> IO:  #686 (line in Coconut source)
    """
    putDoc :: Doc AnsiStyle -> IO ()
    -- (Prettyprinter.Util) print doc with the default options
    """  #690 (line in Coconut source)
    return _coconut_tail_call(putStr, str(_doc(doc)))  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putDoc)  #693 (line in Coconut source)

__all__ = ["Doc", "pretty", "viaShow", "unsafeViaShow", "emptyDoc", "hardline", "line", "line_", "softline", "softline_", "group", "flatAlt", "nest", "column", "nesting", "pageWidth", "align", "hang", "indent", "spaces", "width", "fill", "fillBreak", "_coconut_op_U3c_U2b_U3e", "concatWith", "hsep", "vsep", "fillSep", "sep", "hcat", "vcat", "fillCat", "cat", "punctuate", "enclose", "surround", "encloseSep", "list", "tupled", "plural", "squotes", "dquotes", "parens", "angles", "brackets", "braces", "lparen", "rparen", "langle", "rangle", "lbracket", "rbracket", "lbrace", "rbrace", "squote", "dquote", "semi", "colon", "comma", "space", "dot", "slash", "backslash", "equals", "pipe", "annotate", "alterAnnotations", "unAnnotate", "reAnnotate", "PageWidth", "AvailablePerLine", "Unbounded", "LayoutOptions", "defaultLayoutOptions", "SimpleDoc", "SimpleDocStream", "SText", "SLine", "SAnnPush", "SAnnPop", "layoutPretty", "layoutSmart", "layoutCompact", "renderString", "renderStrict", "putDoc"]  #694 (line in Coconut source)
