#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x88bc00c1

# Compiled with Coconut version 3.4.0-post_dev10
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
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.classes import Monadic  #18 (line in Coconut source)
from prelude.base.classes import mconcat  #18 (line in Coconut source)
from prelude.base.foldable import traverse  #19 (line in Coconut source)
from prelude.base.show import showsPrec  #20 (line in Coconut source)
from prelude.Data.List import sortBy as _list_sortBy  #21 (line in Coconut source)
from prelude.Data.List import unfoldr as _list_unfoldr  #21 (line in Coconut source)
import prelude.Data.List as _L  #22 (line in Coconut source)


A = T.TypeVar("A")  #25 (line in Coconut source)
B = T.TypeVar("B")  #26 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #42 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields_Seq(_coconut.typing.Tuple['_coconut_typevar_A_0', ...], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
        __match_args__ = ()  #29 (line in Coconut source)
        def __new__(cls, *items: '_coconut_typevar_A_0'):  #29 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def items(self) -> '_coconut.typing.Tuple[_coconut_typevar_A_0, ...]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields_Seq(_coconut.typing.NamedTuple("Seq", [("items", '_coconut.typing.Tuple[_coconut_typevar_A_0, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class Seq(_coconut_data_fields_Seq[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
    """
    data Seq a
    -- Seq(x, y, z) is the sequence [x, y, z]; use fromList for iterables
    """  #33 (line in Coconut source)

    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    if TYPE_CHECKING:  #29 (line in Coconut source)
        _coconut_data_starred = True  #29 (line in Coconut source)
    else:  #29 (line in Coconut source)
        __match_args__ = ()  #29 (line in Coconut source)

    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        items: _coconut.typing.Tuple[_coconut_typevar_A_0, ...]  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    def __new__(cls, *items: _coconut_typevar_A_0):  #29 (line in Coconut source)
        return _coconut.tuple.__new__(cls, items)  #29 (line in Coconut source)
    _coconut_data_star_field = "items"  #29 (line in Coconut source)
    def __repr__(self):  #29 (line in Coconut source)
        return "Seq(*items=%r)" % (_coconut_tuple_getitem(self, _coconut_all_fields),)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        @_coconut.classmethod  #29 (line in Coconut source)
        def _make(cls, iterable, *, new=_coconut.tuple.__new__, len=None):  #29 (line in Coconut source)
            return new(cls, iterable)  #29 (line in Coconut source)
        def _asdict(self):  #29 (line in Coconut source)
            return _coconut.OrderedDict([("items", _coconut_tuple_getitem(self, _coconut_all_fields))])  #29 (line in Coconut source)
        def _replace(_self, **kwds):  #29 (line in Coconut source)
            result = _self._make(kwds.pop("items", _coconut_tuple_getitem(_self, _coconut_all_fields)))  #29 (line in Coconut source)
            if kwds:  #29 (line in Coconut source)
                raise _coconut.TypeError("Got unexpected field names: " + _coconut.repr(kwds.keys()))  #29 (line in Coconut source)
            return result  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def items(self) -> _coconut.typing.Tuple[_coconut_typevar_A_0, ...]:  #29 (line in Coconut source)
            return _coconut_tuple_getitem(self, _coconut_all_fields)  #29 (line in Coconut source)

    def __toList__(self) -> T.Tuple[_coconut_typevar_A_0, ...]:  #35 (line in Coconut source)
        return tuple(self)  #35 (line in Coconut source)


    @_coconut_tco  #37 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Seq[_coconut_typevar_B_0]:  #37 (line in Coconut source)
        return _coconut_tail_call_of(Seq)(*map(func, self))  #37 (line in Coconut source)


    @staticmethod  #39 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def __pure__(x: T.Any) -> Seq[T.Any]:  #40 (line in Coconut source)
        return _coconut_tail_call_of(Seq)(x)  #40 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Seq[_coconut_typevar_B_1]]) -> Seq[_coconut_typevar_B_1]:  #42 (line in Coconut source)
        return _coconut_tail_call_of(Seq)(*(y for x in self for y in func(x)))  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __mappend__(self, other: Seq[_coconut_typevar_A_0]) -> Seq[_coconut_typevar_A_0]:  #44 (line in Coconut source)
        return _coconut_tail_call_of(Seq)(*self, *other)  #44 (line in Coconut source)


    @staticmethod  #46 (line in Coconut source)
    @_coconut_tco  #47 (line in Coconut source)
    def __mempty__() -> Seq[T.Any]:  #47 (line in Coconut source)
        return _coconut_tail_call_of(Seq)()  #47 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    @_coconut_tco  #50 (line in Coconut source)
    def __empty__() -> Seq[T.Any]:  #50 (line in Coconut source)
        return _coconut_tail_call_of(Seq)()  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __alt__(self, other: Seq[_coconut_typevar_A_0]) -> Seq[_coconut_typevar_A_0]:  #52 (line in Coconut source)
        return _coconut_tail_call_of(Seq)(*self, *other)  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #54 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(fromList, traverse(func, list(self)))  #54 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #56 (line in Coconut source)
        _coconut_where_inner_0 = "fromList " + showsPrec(11, list(self))("")  #58 (line in Coconut source)


        return lambda s: ("(" + _coconut_where_inner_0 + ")" if d > 10 else _coconut_where_inner_0) + s  #57 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #56 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #61 (line in Coconut source)
class _coconut_union_ViewL(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #61 (line in Coconut source)
    """
    data ViewL a = EmptyL | a :< Seq a
    -- the view of a sequence from its left end
    """  #65 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    if TYPE_CHECKING:  #61 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ViewL[_coconut.typing.Any]], ...]]'  #61 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ViewL[_coconut.typing.Any]]]'  #61 (line in Coconut source)
    else:  #61 (line in Coconut source)
        _coconut_union_variants = ('EmptyL', 'ConsL')  #61 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ViewL'))(_coconut_union_ViewL)  #61 (line in Coconut source)
class EmptyL(_coconut_union_ViewL[_coconut_typevar_A_1], _coconut.collections.namedtuple("EmptyL", ()), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ()  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)

if TYPE_CHECKING:  #67 (line in Coconut source)
    class _coconut_data_fields_ConsL(_coconut.typing.Tuple['_coconut_typevar_A_1', 'Seq[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #67 (line in Coconut source)
        __match_args__ = ('head', 'tail')  #67 (line in Coconut source)
        def __new__(cls, head: '_coconut_typevar_A_1', tail: 'Seq[_coconut_typevar_A_1]'):  #67 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def head(self) -> '_coconut_typevar_A_1':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
        @_coconut.property  #67 (line in Coconut source)
        def tail(self) -> 'Seq[_coconut_typevar_A_1]':  #67 (line in Coconut source)
            raise _coconut.NotImplementedError()  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    class _coconut_data_fields_ConsL(_coconut.typing.NamedTuple("ConsL", [("head", '_coconut_typevar_A_1'), ("tail", 'Seq[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #67 (line in Coconut source)
        __slots__ = ()  #67 (line in Coconut source)
class ConsL(_coconut_union_ViewL[_coconut_typevar_A_1], _coconut_data_fields_ConsL[_coconut_typevar_A_1], _coconut.union_variant):  #67 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        head: _coconut_typevar_A_1  #67 (line in Coconut source)
        tail: Seq[_coconut_typevar_A_1]  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('head', 'tail'))  #67 (line in Coconut source)


if TYPE_CHECKING:  #61 (line in Coconut source)
    ViewL = _coconut.typing.Union[EmptyL[_coconut_typevar_A_1], ConsL[_coconut_typevar_A_1]]  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    _coconut_union_ViewL.__union_variants__ = (EmptyL, ConsL)  #61 (line in Coconut source)
    _coconut_union_ViewL.__union__ = _coconut_union_ViewL  #61 (line in Coconut source)
    ViewL = _coconut_union_ViewL  #61 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #70 (line in Coconut source)
class _coconut_union_ViewR(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_2]):  #70 (line in Coconut source)
    """
    data ViewR a = EmptyR | Seq a :> a
    -- the view of a sequence from its right end
    """  #74 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ViewR[_coconut.typing.Any]], ...]]'  #70 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ViewR[_coconut.typing.Any]]]'  #70 (line in Coconut source)
    else:  #70 (line in Coconut source)
        _coconut_union_variants = ('EmptyR', 'SnocR')  #70 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ViewR'))(_coconut_union_ViewR)  #70 (line in Coconut source)
class EmptyR(_coconut_union_ViewR[_coconut_typevar_A_2], _coconut.collections.namedtuple("EmptyR", ()), _coconut.union_variant):  #75 (line in Coconut source)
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

if TYPE_CHECKING:  #76 (line in Coconut source)
    class _coconut_data_fields_SnocR(_coconut.typing.Tuple['Seq[_coconut_typevar_A_2]', '_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #76 (line in Coconut source)
        __match_args__ = ('init', 'last')  #76 (line in Coconut source)
        def __new__(cls, init: 'Seq[_coconut_typevar_A_2]', last: '_coconut_typevar_A_2'):  #76 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def init(self) -> 'Seq[_coconut_typevar_A_2]':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
        @_coconut.property  #76 (line in Coconut source)
        def last(self) -> '_coconut_typevar_A_2':  #76 (line in Coconut source)
            raise _coconut.NotImplementedError()  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    class _coconut_data_fields_SnocR(_coconut.typing.NamedTuple("SnocR", [("init", 'Seq[_coconut_typevar_A_2]'), ("last", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #76 (line in Coconut source)
        __slots__ = ()  #76 (line in Coconut source)
class SnocR(_coconut_union_ViewR[_coconut_typevar_A_2], _coconut_data_fields_SnocR[_coconut_typevar_A_2], _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('init', 'last')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        init: Seq[_coconut_typevar_A_2]  #76 (line in Coconut source)
        last: _coconut_typevar_A_2  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (init, last,) = _coconut.data_field_getters(2)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('init', 'last'))  #76 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    ViewR = _coconut.typing.Union[EmptyR[_coconut_typevar_A_2], SnocR[_coconut_typevar_A_2]]  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _coconut_union_ViewR.__union_variants__ = (EmptyR, SnocR)  #70 (line in Coconut source)
    _coconut_union_ViewR.__union__ = _coconut_union_ViewR  #70 (line in Coconut source)
    ViewR = _coconut_union_ViewR  #70 (line in Coconut source)

empty: Seq[T.Any] = Seq()  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def singleton(x: A) -> Seq[A]:  #82 (line in Coconut source)
    """
    singleton :: a -> Seq a
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(x)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def fromList(xs: _coconut.typing.Iterable[A]) -> Seq[A]:  #89 (line in Coconut source)
    """
    fromList :: [a] -> Seq a
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*xs)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #89 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def fromFunction(n: int, func: _coconut.typing.Callable[[int], A]) -> Seq[A]:  #96 (line in Coconut source)
    """
    fromFunction :: Int -> (Int -> a) -> Seq a
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*map(func, range(n)))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFunction)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def replicate(n: int, x: A) -> Seq[A]:  #103 (line in Coconut source)
    """
    replicate :: Int -> a -> Seq a
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*(x,) * max(n, 0))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def iterateN(n: int, func: _coconut.typing.Callable[[A], A], x: A) -> Seq[A]:  #110 (line in Coconut source)
    """
    iterateN :: Int -> (a -> a) -> a -> Seq a
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*_coconut_iter_getitem(iterate(func, x), _coconut.slice(None, max(n, 0))))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateN)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[B], Maybe[(_coconut.typing.Tuple[A, B])]], seed: B) -> Seq[A]:  #117 (line in Coconut source)
    """
    unfoldr :: (b -> Maybe (a, b)) -> b -> Seq a
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_list_unfoldr(func, seed))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def cons(x: A, s: Seq[A]) -> Seq[A]:  #124 (line in Coconut source)
    """
    (<|) :: a -> Seq a -> Seq a
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(x, *s)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def snoc(s: Seq[A], x: A) -> Seq[A]:  #131 (line in Coconut source)
    """
    (|>) :: Seq a -> a -> Seq a
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*s, x)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def append(s: Seq[A], t: Seq[A]) -> Seq[A]:  #138 (line in Coconut source)
    """
    (><) :: Seq a -> Seq a -> Seq a
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*s, *t)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #138 (line in Coconut source)


def null(s: Seq[T.Any]) -> bool:  #145 (line in Coconut source)
    """
    null :: Seq a -> Bool
    """  #148 (line in Coconut source)
    return not s  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #145 (line in Coconut source)


def length(s: Seq[T.Any]) -> int:  #152 (line in Coconut source)
    """
    length :: Seq a -> Int
    """  #155 (line in Coconut source)
    return len(s)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def viewl(s: Seq[A]) -> ViewL[A]:  #159 (line in Coconut source)
    """
    viewl :: Seq a -> ViewL a
    """  #162 (line in Coconut source)
    if s:  #163 (line in Coconut source)
        return _coconut_tail_call_of(ConsL)(s[0], fromList(s[1:]))  #163 (line in Coconut source)
    return _coconut_tail_call_of(EmptyL)()  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewl)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def viewr(s: Seq[A]) -> ViewR[A]:  #166 (line in Coconut source)
    """
    viewr :: Seq a -> ViewR a
    """  #169 (line in Coconut source)
    if s:  #170 (line in Coconut source)
        return _coconut_tail_call_of(SnocR)(fromList(s[:-1]), s[-1])  #170 (line in Coconut source)
    return _coconut_tail_call_of(EmptyR)()  #170 (line in Coconut source)


# Indexing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewr)  #166 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def lookup(i: int, s: Seq[A]) -> Maybe[A]:  #176 (line in Coconut source)
    """
    lookup :: Int -> Seq a -> Maybe a
    """  #179 (line in Coconut source)
    if 0 <= i < len(s):  #180 (line in Coconut source)
        return _coconut_tail_call_of(Just)(s[i])  #180 (line in Coconut source)
    return nothing  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #176 (line in Coconut source)


def index(s: Seq[A], i: int) -> A:  #183 (line in Coconut source)
    """
    index :: Seq a -> Int -> a
    -- raises IndexError if i is out of range
    """  #187 (line in Coconut source)
    return s[i] if 0 <= i < len(s) else s[len(s)]  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #183 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def adjust(func: _coconut.typing.Callable[[A], A], i: int, s: Seq[A]) -> Seq[A]:  #191 (line in Coconut source)
    """
    adjust :: (a -> a) -> Int -> Seq a -> Seq a
    -- s is unchanged if i is out of range
    """  #195 (line in Coconut source)
    if 0 <= i < len(s):  #196 (line in Coconut source)
        return _coconut_tail_call_of(Seq)(*s[:i], func(s[i]), *s[i + 1:])  #196 (line in Coconut source)
    return s  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #191 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def update(i: int, x: A, s: Seq[A]) -> Seq[A]:  #199 (line in Coconut source)
    """
    update :: Int -> a -> Seq a -> Seq a
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(const(x), i, s)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #199 (line in Coconut source)


def insertAt(i: int, x: A, s: Seq[A]) -> Seq[A]:  #206 (line in Coconut source)
    """
    insertAt :: Int -> a -> Seq a -> Seq a
    -- i is clamped to the sequence's bounds
    """  #210 (line in Coconut source)
    _coconut_where_j_0 = min(max(i, 0), len(s))  #212 (line in Coconut source)


    return Seq(*s[:_coconut_where_j_0], x, *s[_coconut_where_j_0:])  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertAt)  #206 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def deleteAt(i: int, s: Seq[A]) -> Seq[A]:  #215 (line in Coconut source)
    """
    deleteAt :: Int -> Seq a -> Seq a
    """  #218 (line in Coconut source)
    if 0 <= i < len(s):  #219 (line in Coconut source)
        return _coconut_tail_call_of(Seq)(*s[:i], *s[i + 1:])  #219 (line in Coconut source)
    return s  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteAt)  #215 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def take(n: int, s: Seq[A]) -> Seq[A]:  #222 (line in Coconut source)
    """
    take :: Int -> Seq a -> Seq a
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(s[:max(n, 0)])  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #222 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def drop(n: int, s: Seq[A]) -> Seq[A]:  #229 (line in Coconut source)
    """
    drop :: Int -> Seq a -> Seq a
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(s[max(n, 0):])  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #229 (line in Coconut source)


def splitAt(n: int, s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #236 (line in Coconut source)
    """
    splitAt :: Int -> Seq a -> (Seq a, Seq a)
    """  #239 (line in Coconut source)
    return (take(n, s), drop(n, s))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #236 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def chunksOf(n: int, s: Seq[A]) -> Seq[Seq[A]]:  #243 (line in Coconut source)
    """
    chunksOf :: Int -> Seq a -> Seq (Seq a)
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*(fromList(s[i:i + n]) for i in range(0, len(s), n)))  #247 (line in Coconut source)


# Transformations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf)  #243 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def reverse(s: Seq[A]) -> Seq[A]:  #253 (line in Coconut source)
    """
    reverse :: Seq a -> Seq a
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(s[::-1])  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def intersperse(sep: A, s: Seq[A]) -> Seq[A]:  #260 (line in Coconut source)
    """
    intersperse :: a -> Seq a -> Seq a
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*(y for i, x in enumerate(s) for y in ((sep, x) if i else (x,))))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #260 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def mapWithIndex(func: _coconut.typing.Callable[[int, A], B], s: Seq[A]) -> Seq[B]:  #267 (line in Coconut source)
    """
    mapWithIndex :: (Int -> a -> b) -> Seq a -> Seq b
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*(func(i, x) for i, x in enumerate(s)))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithIndex)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def traverseWithIndex(func: _coconut.typing.Callable[[int, A], T.Any], s: Seq[A]) -> T.Any:  #274 (line in Coconut source)
    """
    traverseWithIndex :: Applicative f => (Int -> a -> f b) -> Seq a -> f (Seq b)
    """  #277 (line in Coconut source)
    if TYPE_CHECKING:  #278 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #278 (line in Coconut source)
    else:  #278 (line in Coconut source)
        @_coconut_tco  #278 (line in Coconut source)
        @_coconut_mark_as_match  #278 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #278 (line in Coconut source)
            _coconut_match_check_0 = False  #278 (line in Coconut source)
            _coconut_match_temp_0 = False  #278 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_sentinel  #278 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                i = _coconut_sentinel  #278 (line in Coconut source)
                x = _coconut_sentinel  #278 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #278 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #278 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #278 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #278 (line in Coconut source)
            if _coconut_match_args_len == 1:  #278 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #278 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #278 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #278 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_1[0]  #278 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[1]  #278 (line in Coconut source)
                    if not _coconut_match_kwargs:  #278 (line in Coconut source)
                        _coconut_match_check_0 = True  #278 (line in Coconut source)
            if _coconut_match_check_0:  #278 (line in Coconut source)
                if _coconut_match_set_name_i is not _coconut_sentinel:  #278 (line in Coconut source)
                    i = _coconut_match_set_name_i  #278 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #278 (line in Coconut source)
                    x = _coconut_match_set_name_x  #278 (line in Coconut source)
            if _coconut_match_check_0 and (_coconut_match_temp_0):  #278 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap(fromList, traverse((def ((i, x)) => func(i, x)), list(enumerate(s))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #278 (line in Coconut source)
            if _coconut_match_check_0 is False:  #278 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap(fromList, traverse((def ((i, x)) => func(i, x)), list(enumerate(s))))', _coconut_match_args)  #278 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x)  #278 (line in Coconut source)

    return _coconut_tail_call_of(fmap)(fromList, traverse((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), list(enumerate(s))))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithIndex)  #274 (line in Coconut source)


def foldlWithIndex(func: _coconut.typing.Callable[[B, int, A], B], init: B, s: Seq[A]) -> B:  #281 (line in Coconut source)
    """
    foldlWithIndex :: (b -> Int -> a -> b) -> b -> Seq a -> b
    """  #284 (line in Coconut source)
    return reduce(lambda acc, ix: func(acc, ix[0], ix[1]), enumerate(s), init)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithIndex)  #281 (line in Coconut source)


def foldrWithIndex(func: _coconut.typing.Callable[[int, A, B], B], init: B, s: Seq[A]) -> B:  #288 (line in Coconut source)
    """
    foldrWithIndex :: (Int -> a -> b -> b) -> b -> Seq a -> b
    """  #291 (line in Coconut source)
    return reduce(lambda acc, ix: func(ix[0], ix[1], acc), reversed(list(enumerate(s))), init)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithIndex)  #288 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def filter_(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #295 (line in Coconut source)
    """
    filter :: (a -> Bool) -> Seq a -> Seq a
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*_builtins.filter(pred, s))  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter_)  #295 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #302 (line in Coconut source)
    """
    partition :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #305 (line in Coconut source)
    return (filter_(pred, s), filter_(lambda x: not pred(x), s))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #302 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def scanl(func: _coconut.typing.Callable[[B, A], B], init: B, s: Seq[A]) -> Seq[B]:  #309 (line in Coconut source)
    """
    scanl :: (b -> a -> b) -> b -> Seq a -> Seq b
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*scan(func, s, init))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #309 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def tails(s: Seq[A]) -> Seq[Seq[A]]:  #316 (line in Coconut source)
    """
    tails :: Seq a -> Seq (Seq a)
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*(fromList(s[i:]) for i in range(len(s) + 1)))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def inits(s: Seq[A]) -> Seq[Seq[A]]:  #323 (line in Coconut source)
    """
    inits :: Seq a -> Seq (Seq a)
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*(fromList(s[:i]) for i in range(len(s) + 1)))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #323 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def takeWhileL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #330 (line in Coconut source)
    """
    takeWhileL :: (a -> Bool) -> Seq a -> Seq a
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*takewhile(pred, s))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileL)  #330 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def dropWhileL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #337 (line in Coconut source)
    """
    dropWhileL :: (a -> Bool) -> Seq a -> Seq a
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*dropwhile(pred, s))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileL)  #337 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def takeWhileR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #344 (line in Coconut source)
    """
    takeWhileR :: (a -> Bool) -> Seq a -> Seq a
    -- the longest suffix whose elements satisfy pred (in reverse order,
    --  as in Haskell)
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*takewhile(pred, s[::-1]))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileR)  #344 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def dropWhileR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #353 (line in Coconut source)
    """
    dropWhileR :: (a -> Bool) -> Seq a -> Seq a
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(reverse)(Seq(*dropwhile(pred, s[::-1])))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileR)  #353 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def spanl(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #360 (line in Coconut source)
    """
    spanl :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(len(takeWhileL(pred, s)), s)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanl)  #360 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def breakl(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #367 (line in Coconut source)
    """
    breakl :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(spanl)(lambda x: not pred(x), s)  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakl)  #367 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def elemIndexL(x: A, s: Seq[A]) -> Maybe[int]:  #374 (line in Coconut source)
    """
    elemIndexL :: Eq a => a -> Seq a -> Maybe Int
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(findIndexL)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), s)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexL)  #374 (line in Coconut source)


def findIndexL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Maybe[int]:  #381 (line in Coconut source)
    """
    findIndexL :: (a -> Bool) -> Seq a -> Maybe Int
    """  #384 (line in Coconut source)
    return next((Just(i) for i, x in enumerate(s) if pred(x)), nothing)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexL)  #381 (line in Coconut source)


def elemIndicesL(x: A, s: Seq[A]) -> T.List[int]:  #388 (line in Coconut source)
    """
    elemIndicesL :: Eq a => a -> Seq a -> [Int]
    """  #391 (line in Coconut source)
    return [i for i, y in enumerate(s) if y == x]  #392 (line in Coconut source)


# Sorting and zipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndicesL)  #388 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def sort(s: Seq[A]) -> Seq[A]:  #398 (line in Coconut source)
    """
    sort :: Ord a => Seq a -> Seq a
    """  #401 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*sorted(s))  # type: ignore  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #398 (line in Coconut source)


@_coconut_tco  #405 (line in Coconut source)
def sortBy(cmp: _coconut.typing.Callable[[A, A], Ordering], s: Seq[A]) -> Seq[A]:  #405 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> Seq a -> Seq a
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*_list_sortBy(cmp, list(s)))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #405 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def sortOn(key: _coconut.typing.Callable[[A], T.Any], s: Seq[A]) -> Seq[A]:  #412 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> Seq a -> Seq a
    """  #415 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*sorted(s, key=key))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #412 (line in Coconut source)


unstableSort = sort  #419 (line in Coconut source)
unstableSortBy = sortBy  #420 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def zip_(s: Seq[A], t: Seq[B]) -> Seq[(_coconut.typing.Tuple[A, B])]:  #423 (line in Coconut source)
    """
    zip :: Seq a -> Seq b -> Seq (a, b)
    """  #426 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*zip(s, t))  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip_)  #423 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def zipWith(func: _coconut.typing.Callable[[A, B], T.Any], s: Seq[A], t: Seq[B]) -> Seq[T.Any]:  #430 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> Seq a -> Seq b -> Seq c
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*map(func, s, t))  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #430 (line in Coconut source)


def unzip(s: Seq[(_coconut.typing.Tuple[A, B])]) -> (_coconut.typing.Tuple[Seq[A], Seq[B]]):  #437 (line in Coconut source)
    """
    unzip :: Seq (a, b) -> (Seq a, Seq b)
    """  #440 (line in Coconut source)
    return (Seq(*(a for a, _ in s)), Seq(*(b for _, b in s)))  #441 (line in Coconut source)


# More of containers' API:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #437 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def replicateA(n: int, action: T.Any) -> T.Any:  #447 (line in Coconut source)
    """
    replicateA :: Applicative f => Int -> f a -> f (Seq a)
    """  #450 (line in Coconut source)
    from prelude.Control.Monad import replicateM as _replicateM  #451 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(fromList, _replicateM(n, action))  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateA)  #447 (line in Coconut source)


replicateM = replicateA  #455 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def cycleTaking(n: int, s: Seq[A]) -> Seq[A]:  #458 (line in Coconut source)
    """
    cycleTaking :: Int -> Seq a -> Seq a
    -- the first n elements of s repeated forever
    """  #462 (line in Coconut source)
    if s:  #463 (line in Coconut source)
        return _coconut_tail_call_of(fromList)(_coconut_iter_getitem(cycle(s), _coconut.slice(None, max(n, 0))))  #463 (line in Coconut source)
    return s  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycleTaking)  #458 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def unfoldl(func: _coconut.typing.Callable[[B], Maybe[(_coconut.typing.Tuple[B, A])]], seed: B) -> Seq[A]:  #466 (line in Coconut source)
    """
    unfoldl :: (b -> Maybe (b, a)) -> b -> Seq a
    -- unfoldr's mirror image, which builds the sequence from the right
    """  #470 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #471 (line in Coconut source)
        if TYPE_CHECKING:  #471 (line in Coconut source)
            b = _coconut.typing.cast(_coconut.typing.Any, None)  #471 (line in Coconut source)
        else:  #471 (line in Coconut source)
            try: b = _coconut_lambda_locals_0['b'] if 'b' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #471 (line in Coconut source)
            except _coconut.NameError: pass  #471 (line in Coconut source)
        if TYPE_CHECKING:  #471 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((a, b2)) for [b2, a] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #471 (line in Coconut source)
        else:  #471 (line in Coconut source)
            @_coconut_mark_as_match  #471 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #471 (line in Coconut source)
                _coconut_match_check_1 = False  #471 (line in Coconut source)
                _coconut_match_temp_2 = False  #471 (line in Coconut source)
                _coconut_match_set_name_b2 = _coconut_sentinel  #471 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #471 (line in Coconut source)
                if TYPE_CHECKING:  #471 (line in Coconut source)
                    b2 = _coconut_sentinel  #471 (line in Coconut source)
                    a = _coconut_sentinel  #471 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error()  #471 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #471 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #471 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #471 (line in Coconut source)
                if _coconut_match_args_len == 1:  #471 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #471 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #471 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #471 (line in Coconut source)
                        _coconut_match_set_name_b2 = _coconut_match_temp_3[0]  #471 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_3[1]  #471 (line in Coconut source)
                        if not _coconut_match_kwargs:  #471 (line in Coconut source)
                            _coconut_match_check_1 = True  #471 (line in Coconut source)
                if _coconut_match_check_1:  #471 (line in Coconut source)
                    if _coconut_match_set_name_b2 is not _coconut_sentinel:  #471 (line in Coconut source)
                        b2 = _coconut_match_set_name_b2  #471 (line in Coconut source)
                    if _coconut_match_set_name_a is not _coconut_sentinel:  #471 (line in Coconut source)
                        a = _coconut_match_set_name_a  #471 (line in Coconut source)
                if _coconut_match_check_1 and (_coconut_match_temp_2):  #471 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_list_unfoldr(b => fmap((def ((b2, a)) => (a, b2)), func(b)), seed) |> list |> reversed |> fromList\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #471 (line in Coconut source)
                if _coconut_match_check_1 is False:  #471 (line in Coconut source)
                    raise _coconut_FunctionMatchError('_list_unfoldr(b => fmap((def ((b2, a)) => (a, b2)), func(b)), seed) |> list |> reversed |> fromList', _coconut_match_args)  #471 (line in Coconut source)
                return (a, b2)  #471 (line in Coconut source)

        return _coconut_lambda_1  #471 (line in Coconut source)
    return _coconut_tail_call_of((fromList))((reversed)((list)(_list_unfoldr(lambda b: fmap((((lambda _coconut_lambda_arg_0: ([((a, b2)) for [b2, a] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: b, ))))), func(b)), seed))))  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldl)  #466 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def scanl1(func: _coconut.typing.Callable[[A, A], A], s: Seq[A]) -> Seq[A]:  #474 (line in Coconut source)
    """
    scanl1 :: (a -> a -> a) -> Seq a -> Seq a
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_L.scanl1(func, list(s)))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #474 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def scanr(func: _coconut.typing.Callable[[A, B], B], init: B, s: Seq[A]) -> Seq[B]:  #481 (line in Coconut source)
    """
    scanr :: (a -> b -> b) -> b -> Seq a -> Seq b
    """  #484 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_L.scanr(func, init, list(s)))  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #481 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def scanr1(func: _coconut.typing.Callable[[A, A], A], s: Seq[A]) -> Seq[A]:  #488 (line in Coconut source)
    """
    scanr1 :: (a -> a -> a) -> Seq a -> Seq a
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_L.scanr1(func, list(s)))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #488 (line in Coconut source)


def spanr(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #495 (line in Coconut source)
    """
    spanr :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    -- takeWhileR and dropWhileR
    """  #499 (line in Coconut source)
    return (takeWhileR(pred, s), dropWhileR(pred, s))  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanr)  #495 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def breakr(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #503 (line in Coconut source)
    """
    breakr :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #506 (line in Coconut source)
    return _coconut_tail_call_of(spanr)(lambda x: not pred(x), s)  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakr)  #503 (line in Coconut source)


adjust_ = adjust  # adjust' (evaluation is already strict)  #510 (line in Coconut source)


def findIndicesL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> T.List[int]:  #513 (line in Coconut source)
    """
    findIndicesL :: (a -> Bool) -> Seq a -> [Int]
    """  #516 (line in Coconut source)
    return [i for i, x in enumerate(s) if pred(x)]  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndicesL)  #513 (line in Coconut source)


def findIndicesR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> T.List[int]:  #520 (line in Coconut source)
    """
    findIndicesR :: (a -> Bool) -> Seq a -> [Int]
    -- from the right
    """  #524 (line in Coconut source)
    return findIndicesL(pred, s)[::-1]  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndicesR)  #520 (line in Coconut source)


def findIndexR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Maybe[int]:  #528 (line in Coconut source)
    """
    findIndexR :: (a -> Bool) -> Seq a -> Maybe Int
    -- the last index whose element satisfies pred
    """  #532 (line in Coconut source)
    return (lambda ixs: Just(ixs[0]) if ixs else nothing)(findIndicesR(pred, s))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexR)  #528 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def elemIndexR(x: A, s: Seq[A]) -> Maybe[int]:  #536 (line in Coconut source)
    """
    elemIndexR :: Eq a => a -> Seq a -> Maybe Int
    """  #539 (line in Coconut source)
    return _coconut_tail_call_of(findIndexR)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), s)  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexR)  #536 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def elemIndicesR(x: A, s: Seq[A]) -> T.List[int]:  #543 (line in Coconut source)
    """
    elemIndicesR :: Eq a => a -> Seq a -> [Int]
    """  #546 (line in Coconut source)
    return _coconut_tail_call_of(findIndicesR)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), s)  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndicesR)  #543 (line in Coconut source)


@_coconut_tco  #550 (line in Coconut source)
def foldMapWithIndex(func: _coconut.typing.Callable[[int, A], T.Any], s: Seq[A]) -> T.Any:  #550 (line in Coconut source)
    """
    foldMapWithIndex :: Monoid m => (Int -> a -> m) -> Seq a -> m
    """  #553 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)([func(i, x) for i, x in enumerate(s)])  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapWithIndex)  #550 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def zip3(s: Seq[A], t: Seq[B], u: Seq[T.Any]) -> Seq[(_coconut.typing.Tuple[A, B, T.Any])]:  #557 (line in Coconut source)
    """
    zip3 :: Seq a -> Seq b -> Seq c -> Seq (a, b, c)
    """  #560 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*zip(s, t, u))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #557 (line in Coconut source)


@_coconut_tco  #564 (line in Coconut source)
def zipWith3(func: _coconut.typing.Callable[[A, B, T.Any], T.Any], s: Seq[A], t: Seq[B], u: Seq[T.Any]) -> Seq[T.Any]:  #564 (line in Coconut source)
    """
    zipWith3 :: (a -> b -> c -> d) -> Seq a -> Seq b -> Seq c -> Seq d
    """  #567 (line in Coconut source)
    return _coconut_tail_call_of(Seq)(*map(func, s, t, u))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #564 (line in Coconut source)


@_coconut_tco  #571 (line in Coconut source)
def unzipWith(func: _coconut.typing.Callable[[A], (_coconut.typing.Tuple[T.Any, T.Any])], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[T.Any], Seq[T.Any]]):  #571 (line in Coconut source)
    """
    unzipWith :: (a -> (b, c)) -> Seq a -> (Seq b, Seq c)
    """  #574 (line in Coconut source)
    return _coconut_tail_call_of(unzip)(Seq(*map(func, s)))  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzipWith)  #571 (line in Coconut source)


__all__ = ["Seq", "ViewL", "EmptyL", "ConsL", "ViewR", "EmptyR", "SnocR", "empty", "singleton", "fromList", "fromFunction", "replicate", "iterateN", "unfoldr", "cons", "snoc", "append", "null", "length", "viewl", "viewr", "lookup", "index", "adjust", "update", "insertAt", "deleteAt", "take", "drop", "splitAt", "chunksOf", "reverse", "intersperse", "mapWithIndex", "traverseWithIndex", "foldlWithIndex", "foldrWithIndex", "filter_", "partition", "scanl", "tails", "inits", "takeWhileL", "dropWhileL", "takeWhileR", "dropWhileR", "spanl", "breakl", "elemIndexL", "findIndexL", "elemIndicesL", "sort", "sortBy", "sortOn", "unstableSort", "unstableSortBy", "zip_", "zipWith", "unzip", "replicateA", "replicateM", "cycleTaking", "unfoldl", "scanl1", "scanr", "scanr1", "spanr", "breakr", "adjust_", "findIndicesL", "findIndicesR", "findIndexR", "elemIndexR", "elemIndicesR", "foldMapWithIndex", "zip3", "zipWith3", "unzipWith"]  #578 (line in Coconut source)
