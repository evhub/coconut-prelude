#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x964d7584

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../prelude-source/Data/Sequence.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Sequence: finite sequences, from Haskell's containers.

Seq is a Coconut data type with a starred field, data Seq(*items), so a
Seq is itself the tuple of its elements: Seq(1, 2, 3) has length 3, can
be indexed and sliced, and matches patterns like Seq(x, *rest). It is
shown as "fromList [1,2,3]".

Haskell's x <| s, s |> x, and s >< t (Coconut uses <| and |> for pipes)
are cons(x, s), snoc(s, x), and append(s, t) (or s <> t). Haskell's Seq is
a finger tree; this one is a tuple, so operations at the ends copy it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)
import builtins as _builtins  #15 (line in Coconut source)

from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.base.types import Ordering  #17 (line in Coconut source)
from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.foldable import traverse  #19 (line in Coconut source)
from prelude.base.show import showsPrec  #20 (line in Coconut source)
from prelude.Data.List import sortBy as _list_sortBy  #21 (line in Coconut source)
from prelude.Data.List import unfoldr as _list_unfoldr  #21 (line in Coconut source)


A = T.TypeVar("A")  #24 (line in Coconut source)
B = T.TypeVar("B")  #25 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #36 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #41 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_Seq(_coconut.typing.Tuple['_coconut_typevar_A_0', ...], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __match_args__ = ()  #28 (line in Coconut source)
        def __new__(cls, *items: '_coconut_typevar_A_0'):  #28 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def items(self) -> '_coconut.typing.Tuple[_coconut_typevar_A_0, ...]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_Seq(_coconut.typing.NamedTuple("Seq", [("items", '_coconut.typing.Tuple[_coconut_typevar_A_0, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class Seq(_coconut_data_fields_Seq[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    """
    data Seq a
    -- Seq(x, y, z) is the sequence [x, y, z]; use fromList for iterables
    """  #32 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        _coconut_data_starred = True  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        __match_args__ = ()  #28 (line in Coconut source)

    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    def __new__(cls, *items: _coconut_typevar_A_0):  #28 (line in Coconut source)
        return _coconut.tuple.__new__(cls, items)  #28 (line in Coconut source)
    _coconut_data_star_field = "items"  #28 (line in Coconut source)
    def __repr__(self):  #28 (line in Coconut source)
        return "Seq(*items=%r)" % (_coconut_tuple_getitem(self, _coconut_all_fields),)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        @_coconut.classmethod  #28 (line in Coconut source)
        def _make(cls, iterable, *, new=_coconut.tuple.__new__, len=None):  #28 (line in Coconut source)
            return new(cls, iterable)  #28 (line in Coconut source)
        def _asdict(self):  #28 (line in Coconut source)
            return _coconut.OrderedDict([("items", _coconut_tuple_getitem(self, _coconut_all_fields))])  #28 (line in Coconut source)
        def _replace(_self, **kwds):  #28 (line in Coconut source)
            result = _self._make(kwds.pop("items", _coconut_tuple_getitem(_self, _coconut_all_fields)))  #28 (line in Coconut source)
            if kwds:  #28 (line in Coconut source)
                raise _coconut.ValueError("Got unexpected field names: " + _coconut.repr(kwds.keys()))  #28 (line in Coconut source)
            return result  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def items(self) -> _coconut.typing.Tuple[_coconut_typevar_A_0, ...]:  #28 (line in Coconut source)
            return _coconut_tuple_getitem(self, _coconut_all_fields)  #28 (line in Coconut source)

    def __toList__(self) -> T.Tuple[_coconut_typevar_A_0, ...]:  #34 (line in Coconut source)
        return tuple(self)  #34 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Seq[_coconut_typevar_B_0]:  #36 (line in Coconut source)
        return _coconut_tail_call(Seq, *map(func, self))  #36 (line in Coconut source)


    @staticmethod  #38 (line in Coconut source)
    @_coconut_tco  #39 (line in Coconut source)
    def __pure__(x: T.Any) -> Seq[T.Any]:  #39 (line in Coconut source)
        return _coconut_tail_call(Seq, x)  #39 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Seq[_coconut_typevar_B_1]]) -> Seq[_coconut_typevar_B_1]:  #41 (line in Coconut source)
        return _coconut_tail_call(Seq, *(y for x in self for y in func(x)))  #41 (line in Coconut source)


    @_coconut_tco  #43 (line in Coconut source)
    def __mappend__(self, other: Seq[_coconut_typevar_A_0]) -> Seq[_coconut_typevar_A_0]:  #43 (line in Coconut source)
        return _coconut_tail_call(Seq, *self, *other)  #43 (line in Coconut source)


    @staticmethod  #45 (line in Coconut source)
    @_coconut_tco  #46 (line in Coconut source)
    def __mempty__() -> Seq[T.Any]:  #46 (line in Coconut source)
        return _coconut_tail_call(Seq)  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    @_coconut_tco  #49 (line in Coconut source)
    def __empty__() -> Seq[T.Any]:  #49 (line in Coconut source)
        return _coconut_tail_call(Seq)  #49 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def __alt__(self, other: Seq[_coconut_typevar_A_0]) -> Seq[_coconut_typevar_A_0]:  #51 (line in Coconut source)
        return _coconut_tail_call(Seq, *self, *other)  #51 (line in Coconut source)


    def __traverse__(self, func: T.Any) -> T.Any:  #53 (line in Coconut source)
        return fmap(fromList, traverse(func, list(self)))  #53 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #55 (line in Coconut source)
        _coconut_where_inner_0 = "fromList " + showsPrec(11, list(self))("")  #57 (line in Coconut source)


        return lambda s: ("(" + _coconut_where_inner_0 + ")" if d > 10 else _coconut_where_inner_0) + s  #56 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #60 (line in Coconut source)
class _coconut_union_ViewL(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #60 (line in Coconut source)
    """
    data ViewL a = EmptyL | a :< Seq a
    -- the view of a sequence from its left end
    """  #64 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _coconut_union_variants = ('EmptyL', 'ConsL')  #60 (line in Coconut source)
_coconut_union_ViewL.__name__ = _coconut_union_ViewL.__qualname__ = _coconut_py_str('ViewL')  #60 (line in Coconut source)
class EmptyL(_coconut_union_ViewL[_coconut_typevar_A_1], _coconut.collections.namedtuple("EmptyL", ()), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ()  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)

if TYPE_CHECKING:  #66 (line in Coconut source)
    class _coconut_data_fields_ConsL(_coconut.typing.Tuple['_coconut_typevar_A_1', 'Seq[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #66 (line in Coconut source)
        __match_args__ = ('head', 'tail')  #66 (line in Coconut source)
        def __new__(cls, head: '_coconut_typevar_A_1', tail: 'Seq[_coconut_typevar_A_1]'):  #66 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def head(self) -> '_coconut_typevar_A_1':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
        @_coconut.property  #66 (line in Coconut source)
        def tail(self) -> 'Seq[_coconut_typevar_A_1]':  #66 (line in Coconut source)
            raise _coconut.NotImplementedError()  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    class _coconut_data_fields_ConsL(_coconut.typing.NamedTuple("ConsL", [("head", '_coconut_typevar_A_1'), ("tail", 'Seq[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #66 (line in Coconut source)
        __slots__ = ()  #66 (line in Coconut source)
class ConsL(_coconut_union_ViewL[_coconut_typevar_A_1], _coconut_data_fields_ConsL[_coconut_typevar_A_1], _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)



if TYPE_CHECKING:  #60 (line in Coconut source)
    ViewL = _coconut.typing.Union[EmptyL[_coconut_typevar_A_1], ConsL[_coconut_typevar_A_1]]  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    ViewL = _coconut_union_ViewL  #60 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #69 (line in Coconut source)
class _coconut_union_ViewR(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_2]):  #69 (line in Coconut source)
    """
    data ViewR a = EmptyR | Seq a :> a
    -- the view of a sequence from its right end
    """  #73 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        _coconut_union_variants = ('EmptyR', 'SnocR')  #69 (line in Coconut source)
_coconut_union_ViewR.__name__ = _coconut_union_ViewR.__qualname__ = _coconut_py_str('ViewR')  #69 (line in Coconut source)
class EmptyR(_coconut_union_ViewR[_coconut_typevar_A_2], _coconut.collections.namedtuple("EmptyR", ()), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ()  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)

if TYPE_CHECKING:  #75 (line in Coconut source)
    class _coconut_data_fields_SnocR(_coconut.typing.Tuple['Seq[_coconut_typevar_A_2]', '_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #75 (line in Coconut source)
        __match_args__ = ('init', 'last')  #75 (line in Coconut source)
        def __new__(cls, init: 'Seq[_coconut_typevar_A_2]', last: '_coconut_typevar_A_2'):  #75 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #75 (line in Coconut source)
        @_coconut.property  #75 (line in Coconut source)
        def init(self) -> 'Seq[_coconut_typevar_A_2]':  #75 (line in Coconut source)
            raise _coconut.NotImplementedError()  #75 (line in Coconut source)
        @_coconut.property  #75 (line in Coconut source)
        def last(self) -> '_coconut_typevar_A_2':  #75 (line in Coconut source)
            raise _coconut.NotImplementedError()  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    class _coconut_data_fields_SnocR(_coconut.typing.NamedTuple("SnocR", [("init", 'Seq[_coconut_typevar_A_2]'), ("last", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #75 (line in Coconut source)
        __slots__ = ()  #75 (line in Coconut source)
class SnocR(_coconut_union_ViewR[_coconut_typevar_A_2], _coconut_data_fields_SnocR[_coconut_typevar_A_2], _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('init', 'last')  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return self.__class__ is other.__class__ and _coconut.tuple.__eq__(self, other)  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (init, last,) = _coconut.data_field_getters(2)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)



if TYPE_CHECKING:  #69 (line in Coconut source)
    ViewR = _coconut.typing.Union[EmptyR[_coconut_typevar_A_2], SnocR[_coconut_typevar_A_2]]  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    ViewR = _coconut_union_ViewR  #69 (line in Coconut source)

empty: Seq[T.Any] = Seq()  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def singleton(x: A) -> Seq[A]:  #81 (line in Coconut source)
    """
    singleton :: a -> Seq a
    """  #84 (line in Coconut source)
    return _coconut_tail_call(Seq, x)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #81 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def fromList(xs: _coconut.typing.Iterable[A]) -> Seq[A]:  #88 (line in Coconut source)
    """
    fromList :: [a] -> Seq a
    """  #91 (line in Coconut source)
    return _coconut_tail_call(Seq, *xs)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def fromFunction(n: int, func: _coconut.typing.Callable[[int], A]) -> Seq[A]:  #95 (line in Coconut source)
    """
    fromFunction :: Int -> (Int -> a) -> Seq a
    """  #98 (line in Coconut source)
    return _coconut_tail_call(Seq, *map(func, range(n)))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFunction)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def replicate(n: int, x: A) -> Seq[A]:  #102 (line in Coconut source)
    """
    replicate :: Int -> a -> Seq a
    """  #105 (line in Coconut source)
    return _coconut_tail_call(Seq, *(x,) * max(n, 0))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def iterateN(n: int, func: _coconut.typing.Callable[[A], A], x: A) -> Seq[A]:  #109 (line in Coconut source)
    """
    iterateN :: Int -> (a -> a) -> a -> Seq a
    """  #112 (line in Coconut source)
    return _coconut_tail_call(Seq, *_coconut_iter_getitem(iterate(func, x), _coconut.slice(None, max(n, 0))))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateN)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[B], Maybe[(_coconut.typing.Tuple[A, B])]], seed: B) -> Seq[A]:  #116 (line in Coconut source)
    """
    unfoldr :: (b -> Maybe (a, b)) -> b -> Seq a
    """  #119 (line in Coconut source)
    return _coconut_tail_call(fromList, _list_unfoldr(func, seed))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def cons(x: A, s: Seq[A]) -> Seq[A]:  #123 (line in Coconut source)
    """
    (<|) :: a -> Seq a -> Seq a
    """  #126 (line in Coconut source)
    return _coconut_tail_call(Seq, x, *s)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def snoc(s: Seq[A], x: A) -> Seq[A]:  #130 (line in Coconut source)
    """
    (|>) :: Seq a -> a -> Seq a
    """  #133 (line in Coconut source)
    return _coconut_tail_call(Seq, *s, x)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def append(s: Seq[A], t: Seq[A]) -> Seq[A]:  #137 (line in Coconut source)
    """
    (><) :: Seq a -> Seq a -> Seq a
    """  #140 (line in Coconut source)
    return _coconut_tail_call(Seq, *s, *t)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #137 (line in Coconut source)


def null(s: Seq[T.Any]) -> bool:  #144 (line in Coconut source)
    """
    null :: Seq a -> Bool
    """  #147 (line in Coconut source)
    return not s  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #144 (line in Coconut source)


def length(s: Seq[T.Any]) -> int:  #151 (line in Coconut source)
    """
    length :: Seq a -> Int
    """  #154 (line in Coconut source)
    return len(s)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #151 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def viewl(s: Seq[A]) -> ViewL[A]:  #158 (line in Coconut source)
    """
    viewl :: Seq a -> ViewL a
    """  #161 (line in Coconut source)
    if s:  #162 (line in Coconut source)
        return _coconut_tail_call(ConsL, s[0], fromList(s[1:]))  #162 (line in Coconut source)
    return _coconut_tail_call(EmptyL)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewl)  #158 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def viewr(s: Seq[A]) -> ViewR[A]:  #165 (line in Coconut source)
    """
    viewr :: Seq a -> ViewR a
    """  #168 (line in Coconut source)
    if s:  #169 (line in Coconut source)
        return _coconut_tail_call(SnocR, fromList(s[:-1]), s[-1])  #169 (line in Coconut source)
    return _coconut_tail_call(EmptyR)  #169 (line in Coconut source)


# Indexing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewr)  #165 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def lookup(i: int, s: Seq[A]) -> Maybe[A]:  #175 (line in Coconut source)
    """
    lookup :: Int -> Seq a -> Maybe a
    """  #178 (line in Coconut source)
    if 0 <= i < len(s):  #179 (line in Coconut source)
        return _coconut_tail_call(Just, s[i])  #179 (line in Coconut source)
    return nothing  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #175 (line in Coconut source)


def index(s: Seq[A], i: int) -> A:  #182 (line in Coconut source)
    """
    index :: Seq a -> Int -> a
    -- raises IndexError if i is out of range
    """  #186 (line in Coconut source)
    return s[i] if 0 <= i < len(s) else s[len(s)]  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #182 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def adjust(func: _coconut.typing.Callable[[A], A], i: int, s: Seq[A]) -> Seq[A]:  #190 (line in Coconut source)
    """
    adjust :: (a -> a) -> Int -> Seq a -> Seq a
    -- s is unchanged if i is out of range
    """  #194 (line in Coconut source)
    if 0 <= i < len(s):  #195 (line in Coconut source)
        return _coconut_tail_call(Seq, *s[:i], func(s[i]), *s[i + 1:])  #195 (line in Coconut source)
    return s  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #190 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def update(i: int, x: A, s: Seq[A]) -> Seq[A]:  #198 (line in Coconut source)
    """
    update :: Int -> a -> Seq a -> Seq a
    """  #201 (line in Coconut source)
    return _coconut_tail_call(adjust, const(x), i, s)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #198 (line in Coconut source)


def insertAt(i: int, x: A, s: Seq[A]) -> Seq[A]:  #205 (line in Coconut source)
    """
    insertAt :: Int -> a -> Seq a -> Seq a
    -- i is clamped to the sequence's bounds
    """  #209 (line in Coconut source)
    _coconut_where_j_0 = min(max(i, 0), len(s))  #211 (line in Coconut source)


    return Seq(*s[:_coconut_where_j_0], x, *s[_coconut_where_j_0:])  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertAt)  #205 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def deleteAt(i: int, s: Seq[A]) -> Seq[A]:  #214 (line in Coconut source)
    """
    deleteAt :: Int -> Seq a -> Seq a
    """  #217 (line in Coconut source)
    if 0 <= i < len(s):  #218 (line in Coconut source)
        return _coconut_tail_call(Seq, *s[:i], *s[i + 1:])  #218 (line in Coconut source)
    return s  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteAt)  #214 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def take(n: int, s: Seq[A]) -> Seq[A]:  #221 (line in Coconut source)
    """
    take :: Int -> Seq a -> Seq a
    """  #224 (line in Coconut source)
    return _coconut_tail_call(fromList, s[:max(n, 0)])  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #221 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def drop(n: int, s: Seq[A]) -> Seq[A]:  #228 (line in Coconut source)
    """
    drop :: Int -> Seq a -> Seq a
    """  #231 (line in Coconut source)
    return _coconut_tail_call(fromList, s[max(n, 0):])  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #228 (line in Coconut source)


def splitAt(n: int, s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #235 (line in Coconut source)
    """
    splitAt :: Int -> Seq a -> (Seq a, Seq a)
    """  #238 (line in Coconut source)
    return (take(n, s), drop(n, s))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #235 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def chunksOf(n: int, s: Seq[A]) -> Seq[Seq[A]]:  #242 (line in Coconut source)
    """
    chunksOf :: Int -> Seq a -> Seq (Seq a)
    """  #245 (line in Coconut source)
    return _coconut_tail_call(Seq, *(fromList(s[i:i + n]) for i in range(0, len(s), n)))  #246 (line in Coconut source)


# Transformations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf)  #242 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def reverse(s: Seq[A]) -> Seq[A]:  #252 (line in Coconut source)
    """
    reverse :: Seq a -> Seq a
    """  #255 (line in Coconut source)
    return _coconut_tail_call(fromList, s[::-1])  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #252 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def intersperse(sep: A, s: Seq[A]) -> Seq[A]:  #259 (line in Coconut source)
    """
    intersperse :: a -> Seq a -> Seq a
    """  #262 (line in Coconut source)
    return _coconut_tail_call(Seq, *(y for i, x in enumerate(s) for y in ((sep, x) if i else (x,))))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #259 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def mapWithIndex(func: _coconut.typing.Callable[[int, A], B], s: Seq[A]) -> Seq[B]:  #266 (line in Coconut source)
    """
    mapWithIndex :: (Int -> a -> b) -> Seq a -> Seq b
    """  #269 (line in Coconut source)
    return _coconut_tail_call(Seq, *(func(i, x) for i, x in enumerate(s)))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithIndex)  #266 (line in Coconut source)


def traverseWithIndex(func: _coconut.typing.Callable[[int, A], T.Any], s: Seq[A]) -> T.Any:  #273 (line in Coconut source)
    """
    traverseWithIndex :: Applicative f => (Int -> a -> f b) -> Seq a -> f (Seq b)
    """  #276 (line in Coconut source)
    if TYPE_CHECKING:  #277 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #277 (line in Coconut source)
    else:  #277 (line in Coconut source)
        @_coconut_tco  #277 (line in Coconut source)
        @_coconut_mark_as_match  #277 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #277 (line in Coconut source)
            _coconut_match_check_0 = False  #277 (line in Coconut source)
            _coconut_match_temp_0 = False  #277 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_sentinel  #277 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #277 (line in Coconut source)
            if TYPE_CHECKING:  #277 (line in Coconut source)
                i = _coconut_sentinel  #277 (line in Coconut source)
                x = _coconut_sentinel  #277 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #277 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #277 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #277 (line in Coconut source)
            if _coconut.len(_coconut_match_args) == 1:  #277 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #277 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #277 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #277 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_1[0]  #277 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[1]  #277 (line in Coconut source)
                    if not _coconut_match_kwargs:  #277 (line in Coconut source)
                        _coconut_match_check_0 = True  #277 (line in Coconut source)
            if _coconut_match_check_0:  #277 (line in Coconut source)
                if _coconut_match_set_name_i is not _coconut_sentinel:  #277 (line in Coconut source)
                    i = _coconut_match_set_name_i  #277 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #277 (line in Coconut source)
                    x = _coconut_match_set_name_x  #277 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_0):  #277 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap(fromList, traverse((def ((i, x)) => func(i, x)), list(enumerate(s))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #277 (line in Coconut source)
            if _coconut_match_check_0 is False:  #277 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap(fromList, traverse((def ((i, x)) => func(i, x)), list(enumerate(s))))', _coconut_match_args)  #277 (line in Coconut source)
            return _coconut_tail_call(func, i, x)  #277 (line in Coconut source)

    return fmap(fromList, traverse((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), list(enumerate(s))))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithIndex)  #273 (line in Coconut source)


def foldlWithIndex(func: _coconut.typing.Callable[[B, int, A], B], init: B, s: Seq[A]) -> B:  #280 (line in Coconut source)
    """
    foldlWithIndex :: (b -> Int -> a -> b) -> b -> Seq a -> b
    """  #283 (line in Coconut source)
    return reduce(lambda acc, ix: func(acc, ix[0], ix[1]), enumerate(s), init)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithIndex)  #280 (line in Coconut source)


def foldrWithIndex(func: _coconut.typing.Callable[[int, A, B], B], init: B, s: Seq[A]) -> B:  #287 (line in Coconut source)
    """
    foldrWithIndex :: (Int -> a -> b -> b) -> b -> Seq a -> b
    """  #290 (line in Coconut source)
    return reduce(lambda acc, ix: func(ix[0], ix[1], acc), reversed(list(enumerate(s))), init)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithIndex)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def filter_(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #294 (line in Coconut source)
    """
    filter :: (a -> Bool) -> Seq a -> Seq a
    """  #297 (line in Coconut source)
    return _coconut_tail_call(Seq, *_builtins.filter(pred, s))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter_)  #294 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #301 (line in Coconut source)
    """
    partition :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #304 (line in Coconut source)
    return (filter_(pred, s), filter_(lambda x: not pred(x), s))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #301 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def scanl(func: _coconut.typing.Callable[[B, A], B], init: B, s: Seq[A]) -> Seq[B]:  #308 (line in Coconut source)
    """
    scanl :: (b -> a -> b) -> b -> Seq a -> Seq b
    """  #311 (line in Coconut source)
    return _coconut_tail_call(Seq, *scan(func, s, init))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #308 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def tails(s: Seq[A]) -> Seq[Seq[A]]:  #315 (line in Coconut source)
    """
    tails :: Seq a -> Seq (Seq a)
    """  #318 (line in Coconut source)
    return _coconut_tail_call(Seq, *(fromList(s[i:]) for i in range(len(s) + 1)))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #315 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def inits(s: Seq[A]) -> Seq[Seq[A]]:  #322 (line in Coconut source)
    """
    inits :: Seq a -> Seq (Seq a)
    """  #325 (line in Coconut source)
    return _coconut_tail_call(Seq, *(fromList(s[:i]) for i in range(len(s) + 1)))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #322 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def takeWhileL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #329 (line in Coconut source)
    """
    takeWhileL :: (a -> Bool) -> Seq a -> Seq a
    """  #332 (line in Coconut source)
    return _coconut_tail_call(Seq, *takewhile(pred, s))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileL)  #329 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def dropWhileL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #336 (line in Coconut source)
    """
    dropWhileL :: (a -> Bool) -> Seq a -> Seq a
    """  #339 (line in Coconut source)
    return _coconut_tail_call(Seq, *dropwhile(pred, s))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileL)  #336 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def takeWhileR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #343 (line in Coconut source)
    """
    takeWhileR :: (a -> Bool) -> Seq a -> Seq a
    -- the longest suffix whose elements satisfy pred (in reverse order,
    --  as in Haskell)
    """  #348 (line in Coconut source)
    return _coconut_tail_call(Seq, *takewhile(pred, s[::-1]))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileR)  #343 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def dropWhileR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #352 (line in Coconut source)
    """
    dropWhileR :: (a -> Bool) -> Seq a -> Seq a
    """  #355 (line in Coconut source)
    return _coconut_tail_call(reverse, Seq(*dropwhile(pred, s[::-1])))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileR)  #352 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def spanl(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #359 (line in Coconut source)
    """
    spanl :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #362 (line in Coconut source)
    return _coconut_tail_call(splitAt, len(takeWhileL(pred, s)), s)  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanl)  #359 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def breakl(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #366 (line in Coconut source)
    """
    breakl :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #369 (line in Coconut source)
    return _coconut_tail_call(spanl, lambda x: not pred(x), s)  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakl)  #366 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def elemIndexL(x: A, s: Seq[A]) -> Maybe[int]:  #373 (line in Coconut source)
    """
    elemIndexL :: Eq a => a -> Seq a -> Maybe Int
    """  #376 (line in Coconut source)
    return _coconut_tail_call(findIndexL, (_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), s)  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexL)  #373 (line in Coconut source)


def findIndexL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Maybe[int]:  #380 (line in Coconut source)
    """
    findIndexL :: (a -> Bool) -> Seq a -> Maybe Int
    """  #383 (line in Coconut source)
    return next((Just(i) for i, x in enumerate(s) if pred(x)), nothing)  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexL)  #380 (line in Coconut source)


def elemIndicesL(x: A, s: Seq[A]) -> T.List[int]:  #387 (line in Coconut source)
    """
    elemIndicesL :: Eq a => a -> Seq a -> [Int]
    """  #390 (line in Coconut source)
    return [i for i, y in enumerate(s) if y == x]  #391 (line in Coconut source)


# Sorting and zipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndicesL)  #387 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def sort(s: Seq[A]) -> Seq[A]:  #397 (line in Coconut source)
    """
    sort :: Ord a => Seq a -> Seq a
    """  #400 (line in Coconut source)
    return _coconut_tail_call(Seq, *sorted(s))  # type: ignore  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #397 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def sortBy(cmp: _coconut.typing.Callable[[A, A], Ordering], s: Seq[A]) -> Seq[A]:  #404 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> Seq a -> Seq a
    """  #407 (line in Coconut source)
    return _coconut_tail_call(Seq, *_list_sortBy(cmp, list(s)))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #404 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def sortOn(key: _coconut.typing.Callable[[A], T.Any], s: Seq[A]) -> Seq[A]:  #411 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> Seq a -> Seq a
    """  #414 (line in Coconut source)
    return _coconut_tail_call(Seq, *sorted(s, key=key))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #411 (line in Coconut source)


unstableSort = sort  #418 (line in Coconut source)
unstableSortBy = sortBy  #419 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def zip_(s: Seq[A], t: Seq[B]) -> Seq[(_coconut.typing.Tuple[A, B])]:  #422 (line in Coconut source)
    """
    zip :: Seq a -> Seq b -> Seq (a, b)
    """  #425 (line in Coconut source)
    return _coconut_tail_call(Seq, *zip(s, t))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip_)  #422 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[A, B], T.Any], s: Seq[A], t: Seq[B]) -> Seq[T.Any]:  #429 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> Seq a -> Seq b -> Seq c
    """  #432 (line in Coconut source)
    return _coconut_tail_call(Seq, *map(func, s, t))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #429 (line in Coconut source)


def unzip(s: Seq[(_coconut.typing.Tuple[A, B])]) -> (_coconut.typing.Tuple[Seq[A], Seq[B]]):  #436 (line in Coconut source)
    """
    unzip :: Seq (a, b) -> (Seq a, Seq b)
    """  #439 (line in Coconut source)
    return (Seq(*(a for a, _ in s)), Seq(*(b for _, b in s)))  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #436 (line in Coconut source)


__all__ = ["Seq", "ViewL", "EmptyL", "ConsL", "ViewR", "EmptyR", "SnocR", "empty", "singleton", "fromList", "fromFunction", "replicate", "iterateN", "unfoldr", "cons", "snoc", "append", "null", "length", "viewl", "viewr", "lookup", "index", "adjust", "update", "insertAt", "deleteAt", "take", "drop", "splitAt", "chunksOf", "reverse", "intersperse", "mapWithIndex", "traverseWithIndex", "foldlWithIndex", "foldrWithIndex", "filter_", "partition", "scanl", "tails", "inits", "takeWhileL", "dropWhileL", "takeWhileR", "dropWhileR", "spanl", "breakl", "elemIndexL", "findIndexL", "elemIndicesL", "sort", "sortBy", "sortOn", "unstableSort", "unstableSortBy", "zip_", "zipWith", "unzip"]  #443 (line in Coconut source)
