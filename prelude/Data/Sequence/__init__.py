#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa81a1f2c

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Data/Sequence/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Sequence: finite sequences, from Haskell's containers.

Seq is a Coconut data type with a starred field, data Seq(*items), so a
Seq is itself the tuple of its elements: Seq(1, 2, 3) has length 3, can
be indexed and sliced, and matches patterns like Seq(x, *rest). It is
shown as "fromList [1,2,3]".

Haskell's x <| s and s |> x (Coconut uses <| and |> for pipes) are
cons(x, s) and snoc(s, x), and the patterns x :<| s, s :|> x, and Empty are
Seq(x, *s), Seq(*s, x), and Seq(). Haskell's Seq is
a finger tree; this one is a tuple, so operations at the ends copy it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #15 (line in Coconut source)
import builtins as _builtins  #16 (line in Coconut source)

from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.base.types import Ordering  #18 (line in Coconut source)
from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import Monadic  #19 (line in Coconut source)
from prelude.base.classes import mconcat  #19 (line in Coconut source)
from prelude.base.foldable import traverse  #20 (line in Coconut source)
from prelude.base.show import showsPrec  #21 (line in Coconut source)
from prelude.Data.List import sortBy as _list_sortBy  #22 (line in Coconut source)
from prelude.Data.List import unfoldr as _list_unfoldr  #22 (line in Coconut source)
from prelude.Data.Array import Array  #23 (line in Coconut source)
from prelude.Data.Array import elems  #23 (line in Coconut source)
import prelude.Data.List as _L  #24 (line in Coconut source)


A = T.TypeVar("A")  #27 (line in Coconut source)
B = T.TypeVar("B")  #28 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #44 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_Seq(_coconut.typing.Tuple['_coconut_typevar_A_0', ...], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __match_args__ = ()  #31 (line in Coconut source)
        def __new__(cls, *items: '_coconut_typevar_A_0'):  #31 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def items(self) -> '_coconut.typing.Tuple[_coconut_typevar_A_0, ...]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_Seq(_coconut.typing.NamedTuple("Seq", [("items", '_coconut.typing.Tuple[_coconut_typevar_A_0, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
    _coconut_data_fields_Seq.items = _coconut.data_star_field_getter(0, "items")  #31 (line in Coconut source)
class Seq(_coconut_data_fields_Seq[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #31 (line in Coconut source)
    """
    data Seq a
    -- Seq(x, y, z) is the sequence [x, y, z]; use fromList for iterables
    """  #35 (line in Coconut source)

    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    if TYPE_CHECKING:  #31 (line in Coconut source)
        _coconut_data_starred = True  #31 (line in Coconut source)
    else:  #31 (line in Coconut source)
        __match_args__ = ()  #31 (line in Coconut source)

    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        items: _coconut.typing.Tuple[_coconut_typevar_A_0, ...]  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    def __new__(cls, *items: _coconut_typevar_A_0):  #31 (line in Coconut source)
        return _coconut.tuple.__new__(cls, items)  #31 (line in Coconut source)
    _coconut_data_star_field = "items"  #31 (line in Coconut source)
    def __repr__(self):  #31 (line in Coconut source)
        return "Seq(*items=%r)" % (_coconut_tuple_getitem(self, _coconut_all_fields),)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        @_coconut.classmethod  #31 (line in Coconut source)
        def _make(cls, iterable, *, new=_coconut.tuple.__new__, len=None):  #31 (line in Coconut source)
            return new(cls, iterable)  #31 (line in Coconut source)
        def _asdict(self):  #31 (line in Coconut source)
            return _coconut.OrderedDict([("items", _coconut_tuple_getitem(self, _coconut_all_fields))])  #31 (line in Coconut source)
        def _replace(_self, **kwds):  #31 (line in Coconut source)
            result = _self._make(kwds.pop("items", _coconut_tuple_getitem(_self, _coconut_all_fields)))  #31 (line in Coconut source)
            if kwds:  #31 (line in Coconut source)
                raise _coconut.TypeError("Got unexpected field names: " + _coconut.repr(_coconut.list(kwds)))  #31 (line in Coconut source)
            return result  #31 (line in Coconut source)

    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #37 (line in Coconut source)
        return list(self)  #37 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Seq[_coconut_typevar_B_0]:  #39 (line in Coconut source)
        return Seq(*map(func, self))  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    def __pure__(x: T.Any) -> Seq[T.Any]:  #42 (line in Coconut source)
        return Seq(x)  #42 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Seq[_coconut_typevar_B_1]]) -> Seq[_coconut_typevar_B_1]:  #44 (line in Coconut source)
        return Seq(*(y for x in self for y in func(x)))  #44 (line in Coconut source)


    def __mappend__(self, other: Seq[_coconut_typevar_A_0]) -> Seq[_coconut_typevar_A_0]:  #46 (line in Coconut source)
        return Seq(*self, *other)  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    def __mempty__() -> Seq[T.Any]:  #49 (line in Coconut source)
        return Seq()  #49 (line in Coconut source)


    @staticmethod  #51 (line in Coconut source)
    def __empty__() -> Seq[T.Any]:  #52 (line in Coconut source)
        return Seq()  #52 (line in Coconut source)


    def __alt__(self, other: Seq[_coconut_typevar_A_0]) -> Seq[_coconut_typevar_A_0]:  #54 (line in Coconut source)
        return Seq(*self, *other)  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #56 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(fromList, traverse(func, list(self)))  #56 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #58 (line in Coconut source)
        _coconut_where_inner_0 = "fromList " + showsPrec(11, list(self))("")  #60 (line in Coconut source)


        return lambda s: ("(" + _coconut_where_inner_0 + ")" if d > 10 else _coconut_where_inner_0) + s  #59 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #58 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #63 (line in Coconut source)
class _coconut_union_ViewL(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #63 (line in Coconut source)
    """
    data ViewL a = EmptyL | a :< Seq a
    -- the view of a sequence from its left end
    """  #67 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    if TYPE_CHECKING:  #63 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ViewL[_coconut.typing.Any]], ...]]'  #63 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ViewL[_coconut.typing.Any]]]'  #63 (line in Coconut source)
    else:  #63 (line in Coconut source)
        _coconut_union_variants = ('EmptyL', 'ConsL')  #63 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ViewL'))(_coconut_union_ViewL)  #63 (line in Coconut source)
class EmptyL(_coconut_union_ViewL[_coconut_typevar_A_1], _coconut.collections.namedtuple("EmptyL", ()), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ()  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

if TYPE_CHECKING:  #69 (line in Coconut source)
    class _coconut_data_fields_ConsL(_coconut.typing.Tuple['_coconut_typevar_A_1', 'Seq[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #69 (line in Coconut source)
        __match_args__ = ('head', 'tail')  #69 (line in Coconut source)
        def __new__(cls, head: '_coconut_typevar_A_1', tail: 'Seq[_coconut_typevar_A_1]'):  #69 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def head(self) -> '_coconut_typevar_A_1':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
        @_coconut.property  #69 (line in Coconut source)
        def tail(self) -> 'Seq[_coconut_typevar_A_1]':  #69 (line in Coconut source)
            raise _coconut.NotImplementedError()  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    class _coconut_data_fields_ConsL(_coconut.typing.NamedTuple("ConsL", [("head", '_coconut_typevar_A_1'), ("tail", 'Seq[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #69 (line in Coconut source)
        __slots__ = ()  #69 (line in Coconut source)
class ConsL(_coconut_union_ViewL[_coconut_typevar_A_1], _coconut_data_fields_ConsL[_coconut_typevar_A_1], _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        head: _coconut_typevar_A_1  #69 (line in Coconut source)
        tail: Seq[_coconut_typevar_A_1]  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('head', 'tail'))  #69 (line in Coconut source)


if TYPE_CHECKING:  #63 (line in Coconut source)
    ViewL = _coconut.typing.Union[EmptyL[_coconut_typevar_A_1], ConsL[_coconut_typevar_A_1]]  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    _coconut_union_ViewL.__union_variants__ = (EmptyL, ConsL)  #63 (line in Coconut source)
    _coconut_union_ViewL.__union__ = _coconut_union_ViewL  #63 (line in Coconut source)
    ViewL = _coconut_union_ViewL  #63 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #72 (line in Coconut source)
class _coconut_union_ViewR(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_2]):  #72 (line in Coconut source)
    """
    data ViewR a = EmptyR | Seq a :> a
    -- the view of a sequence from its right end
    """  #76 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    if TYPE_CHECKING:  #72 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ViewR[_coconut.typing.Any]], ...]]'  #72 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ViewR[_coconut.typing.Any]]]'  #72 (line in Coconut source)
    else:  #72 (line in Coconut source)
        _coconut_union_variants = ('EmptyR', 'SnocR')  #72 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ViewR'))(_coconut_union_ViewR)  #72 (line in Coconut source)
class EmptyR(_coconut_union_ViewR[_coconut_typevar_A_2], _coconut.collections.namedtuple("EmptyR", ()), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ()  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)

if TYPE_CHECKING:  #78 (line in Coconut source)
    class _coconut_data_fields_SnocR(_coconut.typing.Tuple['Seq[_coconut_typevar_A_2]', '_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #78 (line in Coconut source)
        __match_args__ = ('init', 'last')  #78 (line in Coconut source)
        def __new__(cls, init: 'Seq[_coconut_typevar_A_2]', last: '_coconut_typevar_A_2'):  #78 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def init(self) -> 'Seq[_coconut_typevar_A_2]':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
        @_coconut.property  #78 (line in Coconut source)
        def last(self) -> '_coconut_typevar_A_2':  #78 (line in Coconut source)
            raise _coconut.NotImplementedError()  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    class _coconut_data_fields_SnocR(_coconut.typing.NamedTuple("SnocR", [("init", 'Seq[_coconut_typevar_A_2]'), ("last", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #78 (line in Coconut source)
        __slots__ = ()  #78 (line in Coconut source)
class SnocR(_coconut_union_ViewR[_coconut_typevar_A_2], _coconut_data_fields_SnocR[_coconut_typevar_A_2], _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('init', 'last')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        init: Seq[_coconut_typevar_A_2]  #78 (line in Coconut source)
        last: _coconut_typevar_A_2  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (init, last,) = _coconut.data_field_getters(2)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('init', 'last'))  #78 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    ViewR = _coconut.typing.Union[EmptyR[_coconut_typevar_A_2], SnocR[_coconut_typevar_A_2]]  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    _coconut_union_ViewR.__union_variants__ = (EmptyR, SnocR)  #72 (line in Coconut source)
    _coconut_union_ViewR.__union__ = _coconut_union_ViewR  #72 (line in Coconut source)
    ViewR = _coconut_union_ViewR  #72 (line in Coconut source)

empty: Seq[T.Any] = Seq()  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)


def singleton(x: A) -> Seq[A]:  #84 (line in Coconut source)
    """
    singleton :: a -> Seq a
    """  #87 (line in Coconut source)
    return Seq(x)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #84 (line in Coconut source)


def fromList(xs: _coconut.typing.Iterable[A]) -> Seq[A]:  #91 (line in Coconut source)
    """
    fromList :: [a] -> Seq a
    """  #94 (line in Coconut source)
    return Seq(*xs)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #91 (line in Coconut source)


def fromFunction(n: int, func: _coconut.typing.Callable[[int], A]) -> Seq[A]:  #98 (line in Coconut source)
    """
    fromFunction :: Int -> (Int -> a) -> Seq a
    """  #101 (line in Coconut source)
    return Seq(*map(func, range(n)))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFunction)  #98 (line in Coconut source)


def replicate(n: int, x: A) -> Seq[A]:  #105 (line in Coconut source)
    """
    replicate :: Int -> a -> Seq a
    """  #108 (line in Coconut source)
    return Seq(*(x,) * max(n, 0))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #105 (line in Coconut source)


def iterateN(n: int, func: _coconut.typing.Callable[[A], A], x: A) -> Seq[A]:  #112 (line in Coconut source)
    """
    iterateN :: Int -> (a -> a) -> a -> Seq a
    """  #115 (line in Coconut source)
    return Seq(*_coconut_iter_getitem(iterate(func, x), _coconut.slice(None, max(n, 0))))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateN)  #112 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[B], Maybe[(_coconut.typing.Tuple[A, B])]], seed: B) -> Seq[A]:  #119 (line in Coconut source)
    """
    unfoldr :: (b -> Maybe (a, b)) -> b -> Seq a
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_list_unfoldr(func, seed))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #119 (line in Coconut source)


def cons(x: A, s: Seq[A]) -> Seq[A]:  #126 (line in Coconut source)
    """
    (<|) :: a -> Seq a -> Seq a
    """  #129 (line in Coconut source)
    return Seq(x, *s)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #126 (line in Coconut source)


def snoc(s: Seq[A], x: A) -> Seq[A]:  #133 (line in Coconut source)
    """
    (|>) :: Seq a -> a -> Seq a
    """  #136 (line in Coconut source)
    return Seq(*s, x)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #133 (line in Coconut source)


def append(s: Seq[A], t: Seq[A]) -> Seq[A]:  #140 (line in Coconut source)
    """
    (><) :: Seq a -> Seq a -> Seq a
    """  #143 (line in Coconut source)
    return Seq(*s, *t)  #144 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #140 (line in Coconut source)


_coconut_op_U3e_U3c = append  #149 (line in Coconut source)


def null(s: Seq[T.Any]) -> bool:  #152 (line in Coconut source)
    """
    null :: Seq a -> Bool
    """  #155 (line in Coconut source)
    return not s  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #152 (line in Coconut source)


def length(s: Seq[T.Any]) -> int:  #159 (line in Coconut source)
    """
    length :: Seq a -> Int
    """  #162 (line in Coconut source)
    return len(s)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #159 (line in Coconut source)


def viewl(s: Seq[A]) -> ViewL[A]:  #166 (line in Coconut source)
    """
    viewl :: Seq a -> ViewL a
    """  #169 (line in Coconut source)
    return ConsL(s[0], fromList(s[1:])) if s else EmptyL()  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewl)  #166 (line in Coconut source)


def viewr(s: Seq[A]) -> ViewR[A]:  #173 (line in Coconut source)
    """
    viewr :: Seq a -> ViewR a
    """  #176 (line in Coconut source)
    return SnocR(fromList(s[:-1]), s[-1]) if s else EmptyR()  #177 (line in Coconut source)


# Indexing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewr)  #173 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def lookup(i: int, s: Seq[A]) -> Maybe[A]:  #183 (line in Coconut source)
    """
    lookup :: Int -> Seq a -> Maybe a
    """  #186 (line in Coconut source)
    if 0 <= i < len(s):  #187 (line in Coconut source)
        return _coconut_tail_call_of(Just)(s[i])  #187 (line in Coconut source)
    return nothing  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #183 (line in Coconut source)


def index(s: Seq[A], i: int) -> A:  #190 (line in Coconut source)
    """
    index :: Seq a -> Int -> a
    -- raises IndexError if i is out of range
    """  #194 (line in Coconut source)
    return s[i] if 0 <= i < len(s) else s[len(s)]  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #190 (line in Coconut source)


def adjust(func: _coconut.typing.Callable[[A], A], i: int, s: Seq[A]) -> Seq[A]:  #198 (line in Coconut source)
    """
    adjust :: (a -> a) -> Int -> Seq a -> Seq a
    -- s is unchanged if i is out of range
    """  #202 (line in Coconut source)
    return Seq(*s[:i], func(s[i]), *s[i + 1:]) if 0 <= i < len(s) else s  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #198 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def update(i: int, x: A, s: Seq[A]) -> Seq[A]:  #206 (line in Coconut source)
    """
    update :: Int -> a -> Seq a -> Seq a
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(const(x), i, s)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #206 (line in Coconut source)


def insertAt(i: int, x: A, s: Seq[A]) -> Seq[A]:  #213 (line in Coconut source)
    """
    insertAt :: Int -> a -> Seq a -> Seq a
    -- i is clamped to the sequence's bounds
    """  #217 (line in Coconut source)
    _coconut_where_j_0 = min(max(i, 0), len(s))  #219 (line in Coconut source)


    return Seq(*s[:_coconut_where_j_0], x, *s[_coconut_where_j_0:])  #218 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertAt)  #213 (line in Coconut source)


def deleteAt(i: int, s: Seq[A]) -> Seq[A]:  #222 (line in Coconut source)
    """
    deleteAt :: Int -> Seq a -> Seq a
    """  #225 (line in Coconut source)
    return Seq(*s[:i], *s[i + 1:]) if 0 <= i < len(s) else s  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteAt)  #222 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def take(n: int, s: Seq[A]) -> Seq[A]:  #229 (line in Coconut source)
    """
    take :: Int -> Seq a -> Seq a
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(s[:max(n, 0)])  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def drop(n: int, s: Seq[A]) -> Seq[A]:  #236 (line in Coconut source)
    """
    drop :: Int -> Seq a -> Seq a
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(s[max(n, 0):])  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #236 (line in Coconut source)


def splitAt(n: int, s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #243 (line in Coconut source)
    """
    splitAt :: Int -> Seq a -> (Seq a, Seq a)
    """  #246 (line in Coconut source)
    return (take(n, s), drop(n, s))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #243 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def takeR(n: int, s: Seq[A]) -> Seq[A]:  #250 (line in Coconut source)
    """
    takeR :: Int -> Seq a -> Seq a
    -- the last n elements
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(drop)(len(s) - max(n, 0), s)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeR)  #250 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def dropR(n: int, s: Seq[A]) -> Seq[A]:  #258 (line in Coconut source)
    """
    dropR :: Int -> Seq a -> Seq a
    -- all but the last n elements
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(take)(len(s) - max(n, 0), s)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropR)  #258 (line in Coconut source)


def splitAtR(n: int, s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #266 (line in Coconut source)
    """
    splitAtR :: Int -> Seq a -> (Seq a, Seq a)
    """  #269 (line in Coconut source)
    return (dropR(n, s), takeR(n, s))  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAtR)  #266 (line in Coconut source)


def chunksOf(n: int, s: Seq[A]) -> Seq[Seq[A]]:  #273 (line in Coconut source)
    """
    chunksOf :: Int -> Seq a -> Seq (Seq a)
    """  #276 (line in Coconut source)
    return Seq(*(fromList(s[i:i + n]) for i in range(0, len(s), n)))  #277 (line in Coconut source)


# Transformations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf)  #273 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def reverse(s: Seq[A]) -> Seq[A]:  #283 (line in Coconut source)
    """
    reverse :: Seq a -> Seq a
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(s[::-1])  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #283 (line in Coconut source)


def intersperse(sep: A, s: Seq[A]) -> Seq[A]:  #290 (line in Coconut source)
    """
    intersperse :: a -> Seq a -> Seq a
    """  #293 (line in Coconut source)
    return Seq(*(y for i, x in enumerate(s) for y in ((sep, x) if i else (x,))))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #290 (line in Coconut source)


def mapWithIndex(func: _coconut.typing.Callable[[int, A], B], s: Seq[A]) -> Seq[B]:  #297 (line in Coconut source)
    """
    mapWithIndex :: (Int -> a -> b) -> Seq a -> Seq b
    """  #300 (line in Coconut source)
    return Seq(*(func(i, x) for i, x in enumerate(s)))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithIndex)  #297 (line in Coconut source)


@_coconut_tco  #304 (line in Coconut source)
def traverseWithIndex(func: _coconut.typing.Callable[[int, A], T.Any], s: Seq[A]) -> T.Any:  #304 (line in Coconut source)
    """
    traverseWithIndex :: Applicative f => (Int -> a -> f b) -> Seq a -> f (Seq b)
    """  #307 (line in Coconut source)
    if TYPE_CHECKING:  #308 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #308 (line in Coconut source)
    else:  #308 (line in Coconut source)
        @_coconut_tco  #308 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #308 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #308 (line in Coconut source)
            _coconut_match_check_0 = False  #308 (line in Coconut source)
            if TYPE_CHECKING:  #308 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #308 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #308 (line in Coconut source)
                i = _coconut_sentinel  #308 (line in Coconut source)
                x = _coconut_sentinel  #308 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #308 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #308 (line in Coconut source)
            if _coconut_match_args_len == 1:  #308 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #308 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #308 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_0[0]  #308 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[1]  #308 (line in Coconut source)
                    if not _coconut_match_kwargs:  #308 (line in Coconut source)
                        _coconut_match_check_0 = True  #308 (line in Coconut source)
            if _coconut_match_check_0:  #308 (line in Coconut source)
                i = _coconut_match_set_name_i  #308 (line in Coconut source)
                x = _coconut_match_set_name_x  #308 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #308 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap(fromList, traverse((def ((i, x)) => func(i, x)), list(enumerate(s))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #308 (line in Coconut source)
            if _coconut_match_check_0 is False:  #308 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap(fromList, traverse((def ((i, x)) => func(i, x)), list(enumerate(s))))', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x)  #308 (line in Coconut source)

    return _coconut_tail_call_of(fmap)(fromList, traverse((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), list(enumerate(s))))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithIndex)  #304 (line in Coconut source)


def foldlWithIndex(func: _coconut.typing.Callable[[B, int, A], B], init: B, s: Seq[A]) -> B:  #311 (line in Coconut source)
    """
    foldlWithIndex :: (b -> Int -> a -> b) -> b -> Seq a -> b
    """  #314 (line in Coconut source)
    return reduce(lambda acc, ix: func(acc, ix[0], ix[1]), enumerate(s), init)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithIndex)  #311 (line in Coconut source)


def foldrWithIndex(func: _coconut.typing.Callable[[int, A, B], B], init: B, s: Seq[A]) -> B:  #318 (line in Coconut source)
    """
    foldrWithIndex :: (Int -> a -> b -> b) -> b -> Seq a -> b
    """  #321 (line in Coconut source)
    return reduce(lambda acc, ix: func(ix[0], ix[1], acc), reversed(list(enumerate(s))), init)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithIndex)  #318 (line in Coconut source)


def filter_(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #325 (line in Coconut source)
    """
    filter :: (a -> Bool) -> Seq a -> Seq a
    """  #328 (line in Coconut source)
    return Seq(*_builtins.filter(pred, s))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter_)  #325 (line in Coconut source)


def mapMaybe(func: _coconut.typing.Callable[[A], Maybe[B]], s: Seq[A]) -> Seq[B]:  #332 (line in Coconut source)
    """
    mapMaybe :: (a -> Maybe b) -> Seq a -> Seq b
    """  #335 (line in Coconut source)
    return Seq(*(y.x for y in map(func, s) if (isinstance)(y, Just)))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #332 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #339 (line in Coconut source)
    """
    partition :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #342 (line in Coconut source)
    return (filter_(pred, s), filter_(lambda x: not pred(x), s))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #339 (line in Coconut source)


def scanl(func: _coconut.typing.Callable[[B, A], B], init: B, s: Seq[A]) -> Seq[B]:  #346 (line in Coconut source)
    """
    scanl :: (b -> a -> b) -> b -> Seq a -> Seq b
    """  #349 (line in Coconut source)
    return Seq(*scan(func, s, init))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #346 (line in Coconut source)


def tails(s: Seq[A]) -> Seq[Seq[A]]:  #353 (line in Coconut source)
    """
    tails :: Seq a -> Seq (Seq a)
    """  #356 (line in Coconut source)
    return Seq(*(fromList(s[i:]) for i in range(len(s) + 1)))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #353 (line in Coconut source)


def inits(s: Seq[A]) -> Seq[Seq[A]]:  #360 (line in Coconut source)
    """
    inits :: Seq a -> Seq (Seq a)
    """  #363 (line in Coconut source)
    return Seq(*(fromList(s[:i]) for i in range(len(s) + 1)))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #360 (line in Coconut source)


def takeWhileL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #367 (line in Coconut source)
    """
    takeWhileL :: (a -> Bool) -> Seq a -> Seq a
    """  #370 (line in Coconut source)
    return Seq(*takewhile(pred, s))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileL)  #367 (line in Coconut source)


def dropWhileL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #374 (line in Coconut source)
    """
    dropWhileL :: (a -> Bool) -> Seq a -> Seq a
    """  #377 (line in Coconut source)
    return Seq(*dropwhile(pred, s))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileL)  #374 (line in Coconut source)


def takeWhileR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #381 (line in Coconut source)
    """
    takeWhileR :: (a -> Bool) -> Seq a -> Seq a
    -- the longest suffix whose elements satisfy pred (in reverse order,
    --  as in Haskell)
    """  #386 (line in Coconut source)
    return Seq(*takewhile(pred, s[::-1]))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileR)  #381 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def dropWhileR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #390 (line in Coconut source)
    """
    dropWhileR :: (a -> Bool) -> Seq a -> Seq a
    """  #393 (line in Coconut source)
    return _coconut_tail_call_of(reverse)(Seq(*dropwhile(pred, s[::-1])))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileR)  #390 (line in Coconut source)


@_coconut_tco  #397 (line in Coconut source)
def spanl(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #397 (line in Coconut source)
    """
    spanl :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(len(takeWhileL(pred, s)), s)  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanl)  #397 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def breakl(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #404 (line in Coconut source)
    """
    breakl :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(spanl)(lambda x: not pred(x), s)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakl)  #404 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def elemIndexL(x: A, s: Seq[A]) -> Maybe[int]:  #411 (line in Coconut source)
    """
    elemIndexL :: Eq a => a -> Seq a -> Maybe Int
    """  #414 (line in Coconut source)
    return _coconut_tail_call_of(findIndexL)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), s)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexL)  #411 (line in Coconut source)


def findIndexL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Maybe[int]:  #418 (line in Coconut source)
    """
    findIndexL :: (a -> Bool) -> Seq a -> Maybe Int
    """  #421 (line in Coconut source)
    return next((Just(i) for i, x in enumerate(s) if pred(x)), nothing)  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexL)  #418 (line in Coconut source)


def elemIndicesL(x: A, s: Seq[A]) -> T.List[int]:  #425 (line in Coconut source)
    """
    elemIndicesL :: Eq a => a -> Seq a -> [Int]
    """  #428 (line in Coconut source)
    return [i for i, y in enumerate(s) if y == x]  #429 (line in Coconut source)


# Sorting and zipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndicesL)  #425 (line in Coconut source)


def sort(s: Seq[A]) -> Seq[A]:  #435 (line in Coconut source)
    """
    sort :: Ord a => Seq a -> Seq a
    """  #438 (line in Coconut source)
    return Seq(*sorted(s))  # type: ignore  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #435 (line in Coconut source)


def sortBy(cmp: _coconut.typing.Callable[[A, A], Ordering], s: Seq[A]) -> Seq[A]:  #442 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> Seq a -> Seq a
    """  #445 (line in Coconut source)
    return Seq(*_list_sortBy(cmp, list(s)))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #442 (line in Coconut source)


def sortOn(key: _coconut.typing.Callable[[A], T.Any], s: Seq[A]) -> Seq[A]:  #449 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> Seq a -> Seq a
    """  #452 (line in Coconut source)
    return Seq(*sorted(s, key=key))  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #449 (line in Coconut source)


unstableSort = sort  #456 (line in Coconut source)
unstableSortBy = sortBy  #457 (line in Coconut source)
unstableSortOn = sortOn  #458 (line in Coconut source)


def zip_(s: Seq[A], t: Seq[B]) -> Seq[(_coconut.typing.Tuple[A, B])]:  #461 (line in Coconut source)
    """
    zip :: Seq a -> Seq b -> Seq (a, b)
    """  #464 (line in Coconut source)
    return Seq(*zip(s, t))  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip_)  #461 (line in Coconut source)


def zipWith(func: _coconut.typing.Callable[[A, B], T.Any], s: Seq[A], t: Seq[B]) -> Seq[T.Any]:  #468 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> Seq a -> Seq b -> Seq c
    """  #471 (line in Coconut source)
    return Seq(*map(func, s, t))  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #468 (line in Coconut source)


def unzip(s: Seq[(_coconut.typing.Tuple[A, B])]) -> (_coconut.typing.Tuple[Seq[A], Seq[B]]):  #475 (line in Coconut source)
    """
    unzip :: Seq (a, b) -> (Seq a, Seq b)
    """  #478 (line in Coconut source)
    return (Seq(*(a for a, _ in s)), Seq(*(b for _, b in s)))  #479 (line in Coconut source)


# More of containers' API:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #475 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def replicateA(n: int, action: T.Any) -> T.Any:  #485 (line in Coconut source)
    """
    replicateA :: Applicative f => Int -> f a -> f (Seq a)
    """  #488 (line in Coconut source)
    from prelude.Control.Monad import replicateM as _replicateM  #489 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(fromList, _replicateM(n, action))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateA)  #485 (line in Coconut source)


replicateM = replicateA  #493 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def cycleTaking(n: int, s: Seq[A]) -> Seq[A]:  #496 (line in Coconut source)
    """
    cycleTaking :: Int -> Seq a -> Seq a
    -- the first n elements of s repeated forever
    """  #500 (line in Coconut source)
    if s:  #501 (line in Coconut source)
        return _coconut_tail_call_of(fromList)(_coconut_iter_getitem(cycle(s), _coconut.slice(None, max(n, 0))))  #501 (line in Coconut source)
    return s  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycleTaking)  #496 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def unfoldl(func: _coconut.typing.Callable[[B], Maybe[(_coconut.typing.Tuple[B, A])]], seed: B) -> Seq[A]:  #504 (line in Coconut source)
    """
    unfoldl :: (b -> Maybe (b, a)) -> b -> Seq a
    -- unfoldr's mirror image, which builds the sequence from the right
    """  #508 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #509 (line in Coconut source)
        if TYPE_CHECKING:  #509 (line in Coconut source)
            b = _coconut.typing.cast(_coconut.typing.Any, None)  #509 (line in Coconut source)
        else:  #509 (line in Coconut source)
            try: b = _coconut_lambda_locals_0['b'] if 'b' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #509 (line in Coconut source)
            except _coconut.NameError: pass  #509 (line in Coconut source)
        if TYPE_CHECKING:  #509 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((a, b2)) for [b2, a] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #509 (line in Coconut source)
        else:  #509 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #509 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #509 (line in Coconut source)
                _coconut_match_check_1 = False  #509 (line in Coconut source)
                if TYPE_CHECKING:  #509 (line in Coconut source)
                    _coconut_match_set_name_b2 = _coconut_sentinel  #509 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #509 (line in Coconut source)
                    b2 = _coconut_sentinel  #509 (line in Coconut source)
                    a = _coconut_sentinel  #509 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #509 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #509 (line in Coconut source)
                if _coconut_match_args_len == 1:  #509 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #509 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #509 (line in Coconut source)
                        _coconut_match_set_name_b2 = _coconut_match_temp_1[0]  #509 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_1[1]  #509 (line in Coconut source)
                        if not _coconut_match_kwargs:  #509 (line in Coconut source)
                            _coconut_match_check_1 = True  #509 (line in Coconut source)
                if _coconut_match_check_1:  #509 (line in Coconut source)
                    b2 = _coconut_match_set_name_b2  #509 (line in Coconut source)
                    a = _coconut_match_set_name_a  #509 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #509 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_list_unfoldr(b => fmap((def ((b2, a)) => (a, b2)), func(b)), seed) |> list |> reversed |> fromList\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #509 (line in Coconut source)
                if _coconut_match_check_1 is False:  #509 (line in Coconut source)
                    raise _coconut_FunctionMatchError('_list_unfoldr(b => fmap((def ((b2, a)) => (a, b2)), func(b)), seed) |> list |> reversed |> fromList', _coconut_match_args, _coconut_match_kwargs)  #509 (line in Coconut source)
                return (a, b2)  #509 (line in Coconut source)

        return _coconut_lambda_1  #509 (line in Coconut source)
    return _coconut_tail_call_of((fromList))((reversed)((list)(_list_unfoldr(lambda b: fmap((((lambda _coconut_lambda_arg_0: ([((a, b2)) for [b2, a] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: b, ))))), func(b)), seed))))  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldl)  #504 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def scanl1(func: _coconut.typing.Callable[[A, A], A], s: Seq[A]) -> Seq[A]:  #512 (line in Coconut source)
    """
    scanl1 :: (a -> a -> a) -> Seq a -> Seq a
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_L.scanl1(func, list(s)))  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #512 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def scanr(func: _coconut.typing.Callable[[A, B], B], init: B, s: Seq[A]) -> Seq[B]:  #519 (line in Coconut source)
    """
    scanr :: (a -> b -> b) -> b -> Seq a -> Seq b
    """  #522 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_L.scanr(func, init, list(s)))  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #519 (line in Coconut source)


@_coconut_tco  #526 (line in Coconut source)
def scanr1(func: _coconut.typing.Callable[[A, A], A], s: Seq[A]) -> Seq[A]:  #526 (line in Coconut source)
    """
    scanr1 :: (a -> a -> a) -> Seq a -> Seq a
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_L.scanr1(func, list(s)))  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #526 (line in Coconut source)


def spanr(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #533 (line in Coconut source)
    """
    spanr :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    -- takeWhileR and dropWhileR
    """  #537 (line in Coconut source)
    return (takeWhileR(pred, s), dropWhileR(pred, s))  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanr)  #533 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def breakr(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #541 (line in Coconut source)
    """
    breakr :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #544 (line in Coconut source)
    return _coconut_tail_call_of(spanr)(lambda x: not pred(x), s)  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakr)  #541 (line in Coconut source)


adjust_ = adjust  # adjust' (evaluation is already strict)  #548 (line in Coconut source)


def findIndicesL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> T.List[int]:  #551 (line in Coconut source)
    """
    findIndicesL :: (a -> Bool) -> Seq a -> [Int]
    """  #554 (line in Coconut source)
    return [i for i, x in enumerate(s) if pred(x)]  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndicesL)  #551 (line in Coconut source)


def findIndicesR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> T.List[int]:  #558 (line in Coconut source)
    """
    findIndicesR :: (a -> Bool) -> Seq a -> [Int]
    -- from the right
    """  #562 (line in Coconut source)
    return findIndicesL(pred, s)[::-1]  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndicesR)  #558 (line in Coconut source)


def findIndexR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Maybe[int]:  #566 (line in Coconut source)
    """
    findIndexR :: (a -> Bool) -> Seq a -> Maybe Int
    -- the last index whose element satisfies pred
    """  #570 (line in Coconut source)
    return (lambda ixs: Just(ixs[0]) if ixs else nothing)(findIndicesR(pred, s))  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexR)  #566 (line in Coconut source)


@_coconut_tco  #574 (line in Coconut source)
def elemIndexR(x: A, s: Seq[A]) -> Maybe[int]:  #574 (line in Coconut source)
    """
    elemIndexR :: Eq a => a -> Seq a -> Maybe Int
    """  #577 (line in Coconut source)
    return _coconut_tail_call_of(findIndexR)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), s)  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexR)  #574 (line in Coconut source)


@_coconut_tco  #581 (line in Coconut source)
def elemIndicesR(x: A, s: Seq[A]) -> T.List[int]:  #581 (line in Coconut source)
    """
    elemIndicesR :: Eq a => a -> Seq a -> [Int]
    """  #584 (line in Coconut source)
    return _coconut_tail_call_of(findIndicesR)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), s)  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndicesR)  #581 (line in Coconut source)


@_coconut_tco  #588 (line in Coconut source)
def foldMapWithIndex(func: _coconut.typing.Callable[[int, A], T.Any], s: Seq[A]) -> T.Any:  #588 (line in Coconut source)
    """
    foldMapWithIndex :: Monoid m => (Int -> a -> m) -> Seq a -> m
    """  #591 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)([func(i, x) for i, x in enumerate(s)])  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapWithIndex)  #588 (line in Coconut source)


def zip3(s: Seq[A], t: Seq[B], u: Seq[T.Any]) -> Seq[(_coconut.typing.Tuple[A, B, T.Any])]:  #595 (line in Coconut source)
    """
    zip3 :: Seq a -> Seq b -> Seq c -> Seq (a, b, c)
    """  #598 (line in Coconut source)
    return Seq(*zip(s, t, u))  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #595 (line in Coconut source)


def zipWith3(func: _coconut.typing.Callable[[A, B, T.Any], T.Any], s: Seq[A], t: Seq[B], u: Seq[T.Any]) -> Seq[T.Any]:  #602 (line in Coconut source)
    """
    zipWith3 :: (a -> b -> c -> d) -> Seq a -> Seq b -> Seq c -> Seq d
    """  #605 (line in Coconut source)
    return Seq(*map(func, s, t, u))  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #602 (line in Coconut source)


def zip4(s: Seq[A], t: Seq[B], u: Seq[T.Any], v: Seq[T.Any]) -> Seq[(_coconut.typing.Tuple[A, B, T.Any, T.Any])]:  #609 (line in Coconut source)
    """
    zip4 :: Seq a -> Seq b -> Seq c -> Seq d -> Seq (a, b, c, d)
    """  #612 (line in Coconut source)
    return Seq(*zip(s, t, u, v))  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip4)  #609 (line in Coconut source)


def zipWith4(  #616 (line in Coconut source)
    func: _coconut.typing.Callable[[A, B, T.Any, T.Any], T.Any], s: Seq[A], t: Seq[B], u: Seq[T.Any], v: Seq[T.Any]  #617 (line in Coconut source)
    ) -> Seq[T.Any]:  #618 (line in Coconut source)
    """
    zipWith4 :: (a -> b -> c -> d -> e) -> Seq a -> Seq b -> Seq c -> Seq d -> Seq e
    """  #621 (line in Coconut source)
    return Seq(*map(func, s, t, u, v))  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith4)  #616 (line in Coconut source)


@_coconut_tco  #625 (line in Coconut source)
def fromArray(arr: Array[A]) -> Seq[A]:  #625 (line in Coconut source)
    """
    fromArray :: Ix i => Array i a -> Seq a
    """  #628 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(elems(arr))  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromArray)  #625 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def unzipWith(func: _coconut.typing.Callable[[A], (_coconut.typing.Tuple[T.Any, T.Any])], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[T.Any], Seq[T.Any]]):  #632 (line in Coconut source)
    """
    unzipWith :: (a -> (b, c)) -> Seq a -> (Seq b, Seq c)
    """  #635 (line in Coconut source)
    return _coconut_tail_call_of(unzip)(Seq(*map(func, s)))  #636 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzipWith)  #632 (line in Coconut source)


__all__ = [  #639 (line in Coconut source)
    "Seq",  #640 (line in Coconut source)
    "ViewL",  #641 (line in Coconut source)
    "EmptyL",  #642 (line in Coconut source)
    "ConsL",  #643 (line in Coconut source)
    "ViewR",  #644 (line in Coconut source)
    "EmptyR",  #645 (line in Coconut source)
    "SnocR",  #646 (line in Coconut source)
    "empty",  #647 (line in Coconut source)
    "singleton",  #648 (line in Coconut source)
    "fromList",  #649 (line in Coconut source)
    "fromFunction",  #650 (line in Coconut source)
    "replicate",  #651 (line in Coconut source)
    "iterateN",  #652 (line in Coconut source)
    "unfoldr",  #653 (line in Coconut source)
    "cons",  #654 (line in Coconut source)
    "snoc",  #655 (line in Coconut source)
    "append",  #656 (line in Coconut source)
    "null",  #657 (line in Coconut source)
    "length",  #658 (line in Coconut source)
    "viewl",  #659 (line in Coconut source)
    "viewr",  #660 (line in Coconut source)
    "lookup",  #661 (line in Coconut source)
    "index",  #662 (line in Coconut source)
    "adjust",  #663 (line in Coconut source)
    "update",  #664 (line in Coconut source)
    "insertAt",  #665 (line in Coconut source)
    "deleteAt",  #666 (line in Coconut source)
    "take",  #667 (line in Coconut source)
    "drop",  #668 (line in Coconut source)
    "splitAt",  #669 (line in Coconut source)
    "chunksOf",  #670 (line in Coconut source)
    "reverse",  #671 (line in Coconut source)
    "intersperse",  #672 (line in Coconut source)
    "mapWithIndex",  #673 (line in Coconut source)
    "traverseWithIndex",  #674 (line in Coconut source)
    "foldlWithIndex",  #675 (line in Coconut source)
    "foldrWithIndex",  #676 (line in Coconut source)
    "filter_",  #677 (line in Coconut source)
    "partition",  #678 (line in Coconut source)
    "scanl",  #679 (line in Coconut source)
    "tails",  #680 (line in Coconut source)
    "inits",  #681 (line in Coconut source)
    "takeWhileL",  #682 (line in Coconut source)
    "dropWhileL",  #683 (line in Coconut source)
    "takeWhileR",  #684 (line in Coconut source)
    "dropWhileR",  #685 (line in Coconut source)
    "spanl",  #686 (line in Coconut source)
    "breakl",  #687 (line in Coconut source)
    "elemIndexL",  #688 (line in Coconut source)
    "findIndexL",  #689 (line in Coconut source)
    "elemIndicesL",  #690 (line in Coconut source)
    "sort",  #691 (line in Coconut source)
    "sortBy",  #692 (line in Coconut source)
    "sortOn",  #693 (line in Coconut source)
    "unstableSort",  #694 (line in Coconut source)
    "unstableSortBy",  #695 (line in Coconut source)
    "zip_",  #696 (line in Coconut source)
    "zipWith",  #697 (line in Coconut source)
    "unzip",  #698 (line in Coconut source)
    "replicateA",  #699 (line in Coconut source)
    "replicateM",  #700 (line in Coconut source)
    "cycleTaking",  #701 (line in Coconut source)
    "unfoldl",  #702 (line in Coconut source)
    "scanl1",  #703 (line in Coconut source)
    "scanr",  #704 (line in Coconut source)
    "scanr1",  #705 (line in Coconut source)
    "spanr",  #706 (line in Coconut source)
    "breakr",  #707 (line in Coconut source)
    "adjust_",  #708 (line in Coconut source)
    "findIndicesL",  #709 (line in Coconut source)
    "findIndicesR",  #710 (line in Coconut source)
    "findIndexR",  #711 (line in Coconut source)
    "elemIndexR",  #712 (line in Coconut source)
    "elemIndicesR",  #713 (line in Coconut source)
    "foldMapWithIndex",  #714 (line in Coconut source)
    "zip3",  #715 (line in Coconut source)
    "zipWith3",  #716 (line in Coconut source)
    "unzipWith",  #717 (line in Coconut source)
    "takeR",  #718 (line in Coconut source)
    "dropR",  #719 (line in Coconut source)
    "splitAtR",  #720 (line in Coconut source)
    "mapMaybe",  #721 (line in Coconut source)
    "unstableSortOn",  #722 (line in Coconut source)
    "zip4",  #723 (line in Coconut source)
    "zipWith4",  #724 (line in Coconut source)
    "fromArray", "_coconut_op_U3e_U3c"]  #725 (line in Coconut source)
