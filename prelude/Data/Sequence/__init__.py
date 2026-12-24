#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x89884de0

# Compiled with Coconut version 3.4.0-post_dev37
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
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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


    @staticmethod  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def __fromList__(xs: T.List[T.Any]) -> Seq[T.Any]:  #59 (line in Coconut source)
        return _coconut_tail_call_of(fromList)(xs)  #59 (line in Coconut source)


    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #61 (line in Coconut source)
        _coconut_where_inner_0 = "fromList " + showsPrec(11, list(self))("")  #63 (line in Coconut source)


        return lambda s: ("(" + _coconut_where_inner_0 + ")" if d > 10 else _coconut_where_inner_0) + s  #62 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('items',))  #61 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #66 (line in Coconut source)
class _coconut_union_ViewL(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #66 (line in Coconut source)
    """
    data ViewL a = EmptyL | a :< Seq a
    -- the view of a sequence from its left end
    """  #70 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    if TYPE_CHECKING:  #66 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ViewL[_coconut.typing.Any]], ...]]'  #66 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ViewL[_coconut.typing.Any]]]'  #66 (line in Coconut source)
    else:  #66 (line in Coconut source)
        _coconut_union_variants = ('EmptyL', 'ConsL')  #66 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ViewL'))(_coconut_union_ViewL)  #66 (line in Coconut source)
class EmptyL(_coconut_union_ViewL[_coconut_typevar_A_1], _coconut.collections.namedtuple("EmptyL", ()), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ()  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)

if TYPE_CHECKING:  #72 (line in Coconut source)
    class _coconut_data_fields_ConsL(_coconut.typing.Tuple['_coconut_typevar_A_1', 'Seq[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #72 (line in Coconut source)
        __match_args__ = ('head', 'tail')  #72 (line in Coconut source)
        def __new__(cls, head: '_coconut_typevar_A_1', tail: 'Seq[_coconut_typevar_A_1]'):  #72 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #72 (line in Coconut source)
        @_coconut.property  #72 (line in Coconut source)
        def head(self) -> '_coconut_typevar_A_1':  #72 (line in Coconut source)
            raise _coconut.NotImplementedError()  #72 (line in Coconut source)
        @_coconut.property  #72 (line in Coconut source)
        def tail(self) -> 'Seq[_coconut_typevar_A_1]':  #72 (line in Coconut source)
            raise _coconut.NotImplementedError()  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    class _coconut_data_fields_ConsL(_coconut.typing.NamedTuple("ConsL", [("head", '_coconut_typevar_A_1'), ("tail", 'Seq[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #72 (line in Coconut source)
        __slots__ = ()  #72 (line in Coconut source)
class ConsL(_coconut_union_ViewL[_coconut_typevar_A_1], _coconut_data_fields_ConsL[_coconut_typevar_A_1], _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('head', 'tail')  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        head: _coconut_typevar_A_1  #72 (line in Coconut source)
        tail: Seq[_coconut_typevar_A_1]  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, tail,) = _coconut.data_field_getters(2)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('head', 'tail'))  #72 (line in Coconut source)


if TYPE_CHECKING:  #66 (line in Coconut source)
    ViewL = _coconut.typing.Union[EmptyL[_coconut_typevar_A_1], ConsL[_coconut_typevar_A_1]]  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    _coconut_union_ViewL.__union_variants__ = (EmptyL, ConsL)  #66 (line in Coconut source)
    _coconut_union_ViewL.__union__ = _coconut_union_ViewL  #66 (line in Coconut source)
    ViewL = _coconut_union_ViewL  #66 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #75 (line in Coconut source)
class _coconut_union_ViewR(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_2]):  #75 (line in Coconut source)
    """
    data ViewR a = EmptyR | Seq a :> a
    -- the view of a sequence from its right end
    """  #79 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    if TYPE_CHECKING:  #75 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_ViewR[_coconut.typing.Any]], ...]]'  #75 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ViewR[_coconut.typing.Any]]]'  #75 (line in Coconut source)
    else:  #75 (line in Coconut source)
        _coconut_union_variants = ('EmptyR', 'SnocR')  #75 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ViewR'))(_coconut_union_ViewR)  #75 (line in Coconut source)
class EmptyR(_coconut_union_ViewR[_coconut_typevar_A_2], _coconut.collections.namedtuple("EmptyR", ()), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ()  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)

if TYPE_CHECKING:  #81 (line in Coconut source)
    class _coconut_data_fields_SnocR(_coconut.typing.Tuple['Seq[_coconut_typevar_A_2]', '_coconut_typevar_A_2'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #81 (line in Coconut source)
        __match_args__ = ('init', 'last')  #81 (line in Coconut source)
        def __new__(cls, init: 'Seq[_coconut_typevar_A_2]', last: '_coconut_typevar_A_2'):  #81 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def init(self) -> 'Seq[_coconut_typevar_A_2]':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
        @_coconut.property  #81 (line in Coconut source)
        def last(self) -> '_coconut_typevar_A_2':  #81 (line in Coconut source)
            raise _coconut.NotImplementedError()  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    class _coconut_data_fields_SnocR(_coconut.typing.NamedTuple("SnocR", [("init", 'Seq[_coconut_typevar_A_2]'), ("last", '_coconut_typevar_A_2')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #81 (line in Coconut source)
        __slots__ = ()  #81 (line in Coconut source)
class SnocR(_coconut_union_ViewR[_coconut_typevar_A_2], _coconut_data_fields_SnocR[_coconut_typevar_A_2], _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('init', 'last')  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        init: Seq[_coconut_typevar_A_2]  #81 (line in Coconut source)
        last: _coconut_typevar_A_2  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (init, last,) = _coconut.data_field_getters(2)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('init', 'last'))  #81 (line in Coconut source)


if TYPE_CHECKING:  #75 (line in Coconut source)
    ViewR = _coconut.typing.Union[EmptyR[_coconut_typevar_A_2], SnocR[_coconut_typevar_A_2]]  #75 (line in Coconut source)
else:  #75 (line in Coconut source)
    _coconut_union_ViewR.__union_variants__ = (EmptyR, SnocR)  #75 (line in Coconut source)
    _coconut_union_ViewR.__union__ = _coconut_union_ViewR  #75 (line in Coconut source)
    ViewR = _coconut_union_ViewR  #75 (line in Coconut source)

empty: Seq[T.Any] = Seq()  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)


def singleton(x: A) -> Seq[A]:  #87 (line in Coconut source)
    """
    singleton :: a -> Seq a
    """  #90 (line in Coconut source)
    return Seq(x)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #87 (line in Coconut source)


def fromList(xs: _coconut.typing.Iterable[A]) -> Seq[A]:  #94 (line in Coconut source)
    """
    fromList :: [a] -> Seq a
    """  #97 (line in Coconut source)
    return Seq(*xs)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #94 (line in Coconut source)


def fromFunction(n: int, func: _coconut.typing.Callable[[int], A]) -> Seq[A]:  #101 (line in Coconut source)
    """
    fromFunction :: Int -> (Int -> a) -> Seq a
    """  #104 (line in Coconut source)
    return Seq(*map(func, range(n)))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromFunction)  #101 (line in Coconut source)


def replicate(n: int, x: A) -> Seq[A]:  #108 (line in Coconut source)
    """
    replicate :: Int -> a -> Seq a
    """  #111 (line in Coconut source)
    return Seq(*(x,) * max(n, 0))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #108 (line in Coconut source)


def iterateN(n: int, func: _coconut.typing.Callable[[A], A], x: A) -> Seq[A]:  #115 (line in Coconut source)
    """
    iterateN :: Int -> (a -> a) -> a -> Seq a
    """  #118 (line in Coconut source)
    return Seq(*_coconut_iter_getitem(iterate(func, x), _coconut.slice(None, max(n, 0))))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateN)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def unfoldr(func: _coconut.typing.Callable[[B], Maybe[(_coconut.typing.Tuple[A, B])]], seed: B) -> Seq[A]:  #122 (line in Coconut source)
    """
    unfoldr :: (b -> Maybe (a, b)) -> b -> Seq a
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_list_unfoldr(func, seed))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #122 (line in Coconut source)


def cons(x: A, s: Seq[A]) -> Seq[A]:  #129 (line in Coconut source)
    """
    (<|) :: a -> Seq a -> Seq a
    """  #132 (line in Coconut source)
    return Seq(x, *s)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #129 (line in Coconut source)


def snoc(s: Seq[A], x: A) -> Seq[A]:  #136 (line in Coconut source)
    """
    (|>) :: Seq a -> a -> Seq a
    """  #139 (line in Coconut source)
    return Seq(*s, x)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #136 (line in Coconut source)


def append(s: Seq[A], t: Seq[A]) -> Seq[A]:  #143 (line in Coconut source)
    """
    (><) :: Seq a -> Seq a -> Seq a
    """  #146 (line in Coconut source)
    return Seq(*s, *t)  #147 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #143 (line in Coconut source)


_coconut_op_U3e_U3c = append  #152 (line in Coconut source)


def null(s: Seq[T.Any]) -> bool:  #155 (line in Coconut source)
    """
    null :: Seq a -> Bool
    """  #158 (line in Coconut source)
    return not s  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #155 (line in Coconut source)


def length(s: Seq[T.Any]) -> int:  #162 (line in Coconut source)
    """
    length :: Seq a -> Int
    """  #165 (line in Coconut source)
    return len(s)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #162 (line in Coconut source)


def viewl(s: Seq[A]) -> ViewL[A]:  #169 (line in Coconut source)
    """
    viewl :: Seq a -> ViewL a
    """  #172 (line in Coconut source)
    return ConsL(s[0], fromList(s[1:])) if s else EmptyL()  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewl)  #169 (line in Coconut source)


def viewr(s: Seq[A]) -> ViewR[A]:  #176 (line in Coconut source)
    """
    viewr :: Seq a -> ViewR a
    """  #179 (line in Coconut source)
    return SnocR(fromList(s[:-1]), s[-1]) if s else EmptyR()  #180 (line in Coconut source)


# Indexing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(viewr)  #176 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def lookup(i: int, s: Seq[A]) -> Maybe[A]:  #186 (line in Coconut source)
    """
    lookup :: Int -> Seq a -> Maybe a
    """  #189 (line in Coconut source)
    if 0 <= i < len(s):  #190 (line in Coconut source)
        return _coconut_tail_call_of(Just)(s[i])  #190 (line in Coconut source)
    return nothing  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #186 (line in Coconut source)


def index(s: Seq[A], i: int) -> A:  #193 (line in Coconut source)
    """
    index :: Seq a -> Int -> a
    -- raises IndexError if i is out of range
    """  #197 (line in Coconut source)
    return s[i] if 0 <= i < len(s) else s[len(s)]  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #193 (line in Coconut source)


def adjust(func: _coconut.typing.Callable[[A], A], i: int, s: Seq[A]) -> Seq[A]:  #201 (line in Coconut source)
    """
    adjust :: (a -> a) -> Int -> Seq a -> Seq a
    -- s is unchanged if i is out of range
    """  #205 (line in Coconut source)
    return Seq(*s[:i], func(s[i]), *s[i + 1:]) if 0 <= i < len(s) else s  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #201 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def update(i: int, x: A, s: Seq[A]) -> Seq[A]:  #209 (line in Coconut source)
    """
    update :: Int -> a -> Seq a -> Seq a
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(const(x), i, s)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #209 (line in Coconut source)


def insertAt(i: int, x: A, s: Seq[A]) -> Seq[A]:  #216 (line in Coconut source)
    """
    insertAt :: Int -> a -> Seq a -> Seq a
    -- i is clamped to the sequence's bounds
    """  #220 (line in Coconut source)
    _coconut_where_j_0 = min(max(i, 0), len(s))  #222 (line in Coconut source)


    return Seq(*s[:_coconut_where_j_0], x, *s[_coconut_where_j_0:])  #221 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertAt)  #216 (line in Coconut source)


def deleteAt(i: int, s: Seq[A]) -> Seq[A]:  #225 (line in Coconut source)
    """
    deleteAt :: Int -> Seq a -> Seq a
    """  #228 (line in Coconut source)
    return Seq(*s[:i], *s[i + 1:]) if 0 <= i < len(s) else s  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteAt)  #225 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def take(n: int, s: Seq[A]) -> Seq[A]:  #232 (line in Coconut source)
    """
    take :: Int -> Seq a -> Seq a
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(s[:max(n, 0)])  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #232 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def drop(n: int, s: Seq[A]) -> Seq[A]:  #239 (line in Coconut source)
    """
    drop :: Int -> Seq a -> Seq a
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(s[max(n, 0):])  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #239 (line in Coconut source)


def splitAt(n: int, s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #246 (line in Coconut source)
    """
    splitAt :: Int -> Seq a -> (Seq a, Seq a)
    """  #249 (line in Coconut source)
    return (take(n, s), drop(n, s))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #246 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def takeR(n: int, s: Seq[A]) -> Seq[A]:  #253 (line in Coconut source)
    """
    takeR :: Int -> Seq a -> Seq a
    -- the last n elements
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(drop)(len(s) - max(n, 0), s)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeR)  #253 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def dropR(n: int, s: Seq[A]) -> Seq[A]:  #261 (line in Coconut source)
    """
    dropR :: Int -> Seq a -> Seq a
    -- all but the last n elements
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(take)(len(s) - max(n, 0), s)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropR)  #261 (line in Coconut source)


def splitAtR(n: int, s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #269 (line in Coconut source)
    """
    splitAtR :: Int -> Seq a -> (Seq a, Seq a)
    """  #272 (line in Coconut source)
    return (dropR(n, s), takeR(n, s))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAtR)  #269 (line in Coconut source)


def chunksOf(n: int, s: Seq[A]) -> Seq[Seq[A]]:  #276 (line in Coconut source)
    """
    chunksOf :: Int -> Seq a -> Seq (Seq a)
    """  #279 (line in Coconut source)
    return Seq(*(fromList(s[i:i + n]) for i in range(0, len(s), n)))  #280 (line in Coconut source)


# Transformations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf)  #276 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def reverse(s: Seq[A]) -> Seq[A]:  #286 (line in Coconut source)
    """
    reverse :: Seq a -> Seq a
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(s[::-1])  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #286 (line in Coconut source)


def intersperse(sep: A, s: Seq[A]) -> Seq[A]:  #293 (line in Coconut source)
    """
    intersperse :: a -> Seq a -> Seq a
    """  #296 (line in Coconut source)
    return Seq(*(y for i, x in enumerate(s) for y in ((sep, x) if i else (x,))))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersperse)  #293 (line in Coconut source)


def mapWithIndex(func: _coconut.typing.Callable[[int, A], B], s: Seq[A]) -> Seq[B]:  #300 (line in Coconut source)
    """
    mapWithIndex :: (Int -> a -> b) -> Seq a -> Seq b
    """  #303 (line in Coconut source)
    return Seq(*(func(i, x) for i, x in enumerate(s)))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithIndex)  #300 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def traverseWithIndex(func: _coconut.typing.Callable[[int, A], T.Any], s: Seq[A]) -> T.Any:  #307 (line in Coconut source)
    """
    traverseWithIndex :: Applicative f => (Int -> a -> f b) -> Seq a -> f (Seq b)
    """  #310 (line in Coconut source)
    if TYPE_CHECKING:  #311 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #311 (line in Coconut source)
    else:  #311 (line in Coconut source)
        @_coconut_tco  #311 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #311 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)
            _coconut_match_check_0 = False  #311 (line in Coconut source)
            if TYPE_CHECKING:  #311 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #311 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #311 (line in Coconut source)
                i = _coconut_sentinel  #311 (line in Coconut source)
                x = _coconut_sentinel  #311 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
            if _coconut_match_args_len == 1:  #311 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #311 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #311 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_0[0]  #311 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[1]  #311 (line in Coconut source)
                    if not _coconut_match_kwargs:  #311 (line in Coconut source)
                        _coconut_match_check_0 = True  #311 (line in Coconut source)
            if _coconut_match_check_0:  #311 (line in Coconut source)
                i = _coconut_match_set_name_i  #311 (line in Coconut source)
                x = _coconut_match_set_name_x  #311 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #311 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'fmap(fromList, traverse((def ((i, x)) => func(i, x)), list(enumerate(s))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #311 (line in Coconut source)
            if _coconut_match_check_0 is False:  #311 (line in Coconut source)
                raise _coconut_FunctionMatchError('fmap(fromList, traverse((def ((i, x)) => func(i, x)), list(enumerate(s))))', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x)  #311 (line in Coconut source)

    return _coconut_tail_call_of(fmap)(fromList, traverse((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), list(enumerate(s))))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithIndex)  #307 (line in Coconut source)


def foldlWithIndex(func: _coconut.typing.Callable[[B, int, A], B], init: B, s: Seq[A]) -> B:  #314 (line in Coconut source)
    """
    foldlWithIndex :: (b -> Int -> a -> b) -> b -> Seq a -> b
    """  #317 (line in Coconut source)
    return reduce(lambda acc, ix: func(acc, ix[0], ix[1]), enumerate(s), init)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithIndex)  #314 (line in Coconut source)


def foldrWithIndex(func: _coconut.typing.Callable[[int, A, B], B], init: B, s: Seq[A]) -> B:  #321 (line in Coconut source)
    """
    foldrWithIndex :: (Int -> a -> b -> b) -> b -> Seq a -> b
    """  #324 (line in Coconut source)
    return reduce(lambda acc, ix: func(ix[0], ix[1], acc), reversed(list(enumerate(s))), init)  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithIndex)  #321 (line in Coconut source)


def filter_(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #328 (line in Coconut source)
    """
    filter :: (a -> Bool) -> Seq a -> Seq a
    """  #331 (line in Coconut source)
    return Seq(*_builtins.filter(pred, s))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter_)  #328 (line in Coconut source)


def mapMaybe(func: _coconut.typing.Callable[[A], Maybe[B]], s: Seq[A]) -> Seq[B]:  #335 (line in Coconut source)
    """
    mapMaybe :: (a -> Maybe b) -> Seq a -> Seq b
    """  #338 (line in Coconut source)
    return Seq(*(y.x for y in map(func, s) if (isinstance)(y, Just)))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #335 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #342 (line in Coconut source)
    """
    partition :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #345 (line in Coconut source)
    return (filter_(pred, s), filter_(lambda x: not pred(x), s))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #342 (line in Coconut source)


def scanl(func: _coconut.typing.Callable[[B, A], B], init: B, s: Seq[A]) -> Seq[B]:  #349 (line in Coconut source)
    """
    scanl :: (b -> a -> b) -> b -> Seq a -> Seq b
    """  #352 (line in Coconut source)
    return Seq(*scan(func, s, init))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #349 (line in Coconut source)


def tails(s: Seq[A]) -> Seq[Seq[A]]:  #356 (line in Coconut source)
    """
    tails :: Seq a -> Seq (Seq a)
    """  #359 (line in Coconut source)
    return Seq(*(fromList(s[i:]) for i in range(len(s) + 1)))  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tails)  #356 (line in Coconut source)


def inits(s: Seq[A]) -> Seq[Seq[A]]:  #363 (line in Coconut source)
    """
    inits :: Seq a -> Seq (Seq a)
    """  #366 (line in Coconut source)
    return Seq(*(fromList(s[:i]) for i in range(len(s) + 1)))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inits)  #363 (line in Coconut source)


def takeWhileL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #370 (line in Coconut source)
    """
    takeWhileL :: (a -> Bool) -> Seq a -> Seq a
    """  #373 (line in Coconut source)
    return Seq(*takewhile(pred, s))  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileL)  #370 (line in Coconut source)


def dropWhileL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #377 (line in Coconut source)
    """
    dropWhileL :: (a -> Bool) -> Seq a -> Seq a
    """  #380 (line in Coconut source)
    return Seq(*dropwhile(pred, s))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileL)  #377 (line in Coconut source)


def takeWhileR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #384 (line in Coconut source)
    """
    takeWhileR :: (a -> Bool) -> Seq a -> Seq a
    -- the longest suffix whose elements satisfy pred (in reverse order,
    --  as in Haskell)
    """  #389 (line in Coconut source)
    return Seq(*takewhile(pred, s[::-1]))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileR)  #384 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def dropWhileR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Seq[A]:  #393 (line in Coconut source)
    """
    dropWhileR :: (a -> Bool) -> Seq a -> Seq a
    """  #396 (line in Coconut source)
    return _coconut_tail_call_of(reverse)(Seq(*dropwhile(pred, s[::-1])))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileR)  #393 (line in Coconut source)


@_coconut_tco  #400 (line in Coconut source)
def spanl(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #400 (line in Coconut source)
    """
    spanl :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(len(takeWhileL(pred, s)), s)  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanl)  #400 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def breakl(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #407 (line in Coconut source)
    """
    breakl :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(spanl)(lambda x: not pred(x), s)  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakl)  #407 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def elemIndexL(x: A, s: Seq[A]) -> Maybe[int]:  #414 (line in Coconut source)
    """
    elemIndexL :: Eq a => a -> Seq a -> Maybe Int
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(findIndexL)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), s)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexL)  #414 (line in Coconut source)


def findIndexL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Maybe[int]:  #421 (line in Coconut source)
    """
    findIndexL :: (a -> Bool) -> Seq a -> Maybe Int
    """  #424 (line in Coconut source)
    return next((Just(i) for i, x in enumerate(s) if pred(x)), nothing)  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexL)  #421 (line in Coconut source)


def elemIndicesL(x: A, s: Seq[A]) -> T.List[int]:  #428 (line in Coconut source)
    """
    elemIndicesL :: Eq a => a -> Seq a -> [Int]
    """  #431 (line in Coconut source)
    return [i for i, y in enumerate(s) if y == x]  #432 (line in Coconut source)


# Sorting and zipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndicesL)  #428 (line in Coconut source)


def sort(s: Seq[A]) -> Seq[A]:  #438 (line in Coconut source)
    """
    sort :: Ord a => Seq a -> Seq a
    """  #441 (line in Coconut source)
    return Seq(*sorted(s))  # type: ignore  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sort)  #438 (line in Coconut source)


def sortBy(cmp: _coconut.typing.Callable[[A, A], Ordering], s: Seq[A]) -> Seq[A]:  #445 (line in Coconut source)
    """
    sortBy :: (a -> a -> Ordering) -> Seq a -> Seq a
    """  #448 (line in Coconut source)
    return Seq(*_list_sortBy(cmp, list(s)))  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortBy)  #445 (line in Coconut source)


def sortOn(key: _coconut.typing.Callable[[A], T.Any], s: Seq[A]) -> Seq[A]:  #452 (line in Coconut source)
    """
    sortOn :: Ord b => (a -> b) -> Seq a -> Seq a
    """  #455 (line in Coconut source)
    return Seq(*sorted(s, key=key))  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sortOn)  #452 (line in Coconut source)


unstableSort = sort  #459 (line in Coconut source)
unstableSortBy = sortBy  #460 (line in Coconut source)
unstableSortOn = sortOn  #461 (line in Coconut source)


def zip_(s: Seq[A], t: Seq[B]) -> Seq[(_coconut.typing.Tuple[A, B])]:  #464 (line in Coconut source)
    """
    zip :: Seq a -> Seq b -> Seq (a, b)
    """  #467 (line in Coconut source)
    return Seq(*zip(s, t))  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip_)  #464 (line in Coconut source)


def zipWith(func: _coconut.typing.Callable[[A, B], T.Any], s: Seq[A], t: Seq[B]) -> Seq[T.Any]:  #471 (line in Coconut source)
    """
    zipWith :: (a -> b -> c) -> Seq a -> Seq b -> Seq c
    """  #474 (line in Coconut source)
    return Seq(*map(func, s, t))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #471 (line in Coconut source)


def unzip(s: Seq[(_coconut.typing.Tuple[A, B])]) -> (_coconut.typing.Tuple[Seq[A], Seq[B]]):  #478 (line in Coconut source)
    """
    unzip :: Seq (a, b) -> (Seq a, Seq b)
    """  #481 (line in Coconut source)
    return (Seq(*(a for a, _ in s)), Seq(*(b for _, b in s)))  #482 (line in Coconut source)


# More of containers' API:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #478 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def replicateA(n: int, action: T.Any) -> T.Any:  #488 (line in Coconut source)
    """
    replicateA :: Applicative f => Int -> f a -> f (Seq a)
    """  #491 (line in Coconut source)
    from prelude.Control.Monad import replicateM as _replicateM  #492 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(fromList, _replicateM(n, action))  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateA)  #488 (line in Coconut source)


replicateM = replicateA  #496 (line in Coconut source)


@_coconut_tco  #499 (line in Coconut source)
def cycleTaking(n: int, s: Seq[A]) -> Seq[A]:  #499 (line in Coconut source)
    """
    cycleTaking :: Int -> Seq a -> Seq a
    -- the first n elements of s repeated forever
    """  #503 (line in Coconut source)
    if s:  #504 (line in Coconut source)
        return _coconut_tail_call_of(fromList)(_coconut_iter_getitem(cycle(s), _coconut.slice(None, max(n, 0))))  #504 (line in Coconut source)
    return s  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycleTaking)  #499 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def unfoldl(func: _coconut.typing.Callable[[B], Maybe[(_coconut.typing.Tuple[B, A])]], seed: B) -> Seq[A]:  #507 (line in Coconut source)
    """
    unfoldl :: (b -> Maybe (b, a)) -> b -> Seq a
    -- unfoldr's mirror image, which builds the sequence from the right
    """  #511 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #512 (line in Coconut source)
        if TYPE_CHECKING:  #512 (line in Coconut source)
            b = _coconut.typing.cast(_coconut.typing.Any, None)  #512 (line in Coconut source)
        else:  #512 (line in Coconut source)
            try: b = _coconut_lambda_locals_0['b'] if 'b' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #512 (line in Coconut source)
            except _coconut.NameError: pass  #512 (line in Coconut source)
        if TYPE_CHECKING:  #512 (line in Coconut source)
            _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((a, b2)) for [b2, a] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #512 (line in Coconut source)
        else:  #512 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #512 (line in Coconut source)
            def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #512 (line in Coconut source)
                _coconut_match_check_1 = False  #512 (line in Coconut source)
                if TYPE_CHECKING:  #512 (line in Coconut source)
                    _coconut_match_set_name_b2 = _coconut_sentinel  #512 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_sentinel  #512 (line in Coconut source)
                    b2 = _coconut_sentinel  #512 (line in Coconut source)
                    a = _coconut_sentinel  #512 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #512 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #512 (line in Coconut source)
                if _coconut_match_args_len == 1:  #512 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #512 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #512 (line in Coconut source)
                        _coconut_match_set_name_b2 = _coconut_match_temp_1[0]  #512 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_1[1]  #512 (line in Coconut source)
                        if not _coconut_match_kwargs:  #512 (line in Coconut source)
                            _coconut_match_check_1 = True  #512 (line in Coconut source)
                if _coconut_match_check_1:  #512 (line in Coconut source)
                    b2 = _coconut_match_set_name_b2  #512 (line in Coconut source)
                    a = _coconut_match_set_name_a  #512 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #512 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'_list_unfoldr(b => fmap((def ((b2, a)) => (a, b2)), func(b)), seed) |> list |> reversed |> fromList\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #512 (line in Coconut source)
                if _coconut_match_check_1 is False:  #512 (line in Coconut source)
                    raise _coconut_FunctionMatchError('_list_unfoldr(b => fmap((def ((b2, a)) => (a, b2)), func(b)), seed) |> list |> reversed |> fromList', _coconut_match_args, _coconut_match_kwargs)  #512 (line in Coconut source)
                return (a, b2)  #512 (line in Coconut source)

        return _coconut_lambda_1  #512 (line in Coconut source)
    return _coconut_tail_call_of((fromList))((reversed)((list)(_list_unfoldr(lambda b: fmap((((lambda _coconut_lambda_arg_0: ([((a, b2)) for [b2, a] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: b, ))))), func(b)), seed))))  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldl)  #507 (line in Coconut source)


@_coconut_tco  #515 (line in Coconut source)
def scanl1(func: _coconut.typing.Callable[[A, A], A], s: Seq[A]) -> Seq[A]:  #515 (line in Coconut source)
    """
    scanl1 :: (a -> a -> a) -> Seq a -> Seq a
    """  #518 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_L.scanl1(func, list(s)))  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #515 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def scanr(func: _coconut.typing.Callable[[A, B], B], init: B, s: Seq[A]) -> Seq[B]:  #522 (line in Coconut source)
    """
    scanr :: (a -> b -> b) -> b -> Seq a -> Seq b
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_L.scanr(func, init, list(s)))  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #522 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def scanr1(func: _coconut.typing.Callable[[A, A], A], s: Seq[A]) -> Seq[A]:  #529 (line in Coconut source)
    """
    scanr1 :: (a -> a -> a) -> Seq a -> Seq a
    """  #532 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_L.scanr1(func, list(s)))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #529 (line in Coconut source)


def spanr(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #536 (line in Coconut source)
    """
    spanr :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    -- takeWhileR and dropWhileR
    """  #540 (line in Coconut source)
    return (takeWhileR(pred, s), dropWhileR(pred, s))  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanr)  #536 (line in Coconut source)


@_coconut_tco  #544 (line in Coconut source)
def breakr(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[A], Seq[A]]):  #544 (line in Coconut source)
    """
    breakr :: (a -> Bool) -> Seq a -> (Seq a, Seq a)
    """  #547 (line in Coconut source)
    return _coconut_tail_call_of(spanr)(lambda x: not pred(x), s)  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakr)  #544 (line in Coconut source)


adjust_ = adjust  # adjust' (evaluation is already strict)  #551 (line in Coconut source)


def findIndicesL(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> T.List[int]:  #554 (line in Coconut source)
    """
    findIndicesL :: (a -> Bool) -> Seq a -> [Int]
    """  #557 (line in Coconut source)
    return [i for i, x in enumerate(s) if pred(x)]  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndicesL)  #554 (line in Coconut source)


def findIndicesR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> T.List[int]:  #561 (line in Coconut source)
    """
    findIndicesR :: (a -> Bool) -> Seq a -> [Int]
    -- from the right
    """  #565 (line in Coconut source)
    return findIndicesL(pred, s)[::-1]  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndicesR)  #561 (line in Coconut source)


def findIndexR(pred: _coconut.typing.Callable[[A], bool], s: Seq[A]) -> Maybe[int]:  #569 (line in Coconut source)
    """
    findIndexR :: (a -> Bool) -> Seq a -> Maybe Int
    -- the last index whose element satisfies pred
    """  #573 (line in Coconut source)
    return (lambda ixs: Just(ixs[0]) if ixs else nothing)(findIndicesR(pred, s))  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexR)  #569 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def elemIndexR(x: A, s: Seq[A]) -> Maybe[int]:  #577 (line in Coconut source)
    """
    elemIndexR :: Eq a => a -> Seq a -> Maybe Int
    """  #580 (line in Coconut source)
    return _coconut_tail_call_of(findIndexR)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), s)  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexR)  #577 (line in Coconut source)


@_coconut_tco  #584 (line in Coconut source)
def elemIndicesR(x: A, s: Seq[A]) -> T.List[int]:  #584 (line in Coconut source)
    """
    elemIndicesR :: Eq a => a -> Seq a -> [Int]
    """  #587 (line in Coconut source)
    return _coconut_tail_call_of(findIndicesR)((_coconut_complex_partial(_coconut.operator.eq, {1: x}, 2, ())), s)  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndicesR)  #584 (line in Coconut source)


@_coconut_tco  #591 (line in Coconut source)
def foldMapWithIndex(func: _coconut.typing.Callable[[int, A], T.Any], s: Seq[A]) -> T.Any:  #591 (line in Coconut source)
    """
    foldMapWithIndex :: Monoid m => (Int -> a -> m) -> Seq a -> m
    """  #594 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)([func(i, x) for i, x in enumerate(s)])  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapWithIndex)  #591 (line in Coconut source)


def zip3(s: Seq[A], t: Seq[B], u: Seq[T.Any]) -> Seq[(_coconut.typing.Tuple[A, B, T.Any])]:  #598 (line in Coconut source)
    """
    zip3 :: Seq a -> Seq b -> Seq c -> Seq (a, b, c)
    """  #601 (line in Coconut source)
    return Seq(*zip(s, t, u))  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #598 (line in Coconut source)


def zipWith3(func: _coconut.typing.Callable[[A, B, T.Any], T.Any], s: Seq[A], t: Seq[B], u: Seq[T.Any]) -> Seq[T.Any]:  #605 (line in Coconut source)
    """
    zipWith3 :: (a -> b -> c -> d) -> Seq a -> Seq b -> Seq c -> Seq d
    """  #608 (line in Coconut source)
    return Seq(*map(func, s, t, u))  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #605 (line in Coconut source)


def zip4(s: Seq[A], t: Seq[B], u: Seq[T.Any], v: Seq[T.Any]) -> Seq[(_coconut.typing.Tuple[A, B, T.Any, T.Any])]:  #612 (line in Coconut source)
    """
    zip4 :: Seq a -> Seq b -> Seq c -> Seq d -> Seq (a, b, c, d)
    """  #615 (line in Coconut source)
    return Seq(*zip(s, t, u, v))  #616 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip4)  #612 (line in Coconut source)


def zipWith4(  #619 (line in Coconut source)
    func: _coconut.typing.Callable[[A, B, T.Any, T.Any], T.Any], s: Seq[A], t: Seq[B], u: Seq[T.Any], v: Seq[T.Any]  #620 (line in Coconut source)
    ) -> Seq[T.Any]:  #621 (line in Coconut source)
    """
    zipWith4 :: (a -> b -> c -> d -> e) -> Seq a -> Seq b -> Seq c -> Seq d -> Seq e
    """  #624 (line in Coconut source)
    return Seq(*map(func, s, t, u, v))  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith4)  #619 (line in Coconut source)


@_coconut_tco  #628 (line in Coconut source)
def fromArray(arr: Array[A]) -> Seq[A]:  #628 (line in Coconut source)
    """
    fromArray :: Ix i => Array i a -> Seq a
    """  #631 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(elems(arr))  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromArray)  #628 (line in Coconut source)


@_coconut_tco  #635 (line in Coconut source)
def unzipWith(func: _coconut.typing.Callable[[A], (_coconut.typing.Tuple[T.Any, T.Any])], s: Seq[A]) -> (_coconut.typing.Tuple[Seq[T.Any], Seq[T.Any]]):  #635 (line in Coconut source)
    """
    unzipWith :: (a -> (b, c)) -> Seq a -> (Seq b, Seq c)
    """  #638 (line in Coconut source)
    return _coconut_tail_call_of(unzip)(Seq(*map(func, s)))  #639 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzipWith)  #635 (line in Coconut source)


__all__ = [  #642 (line in Coconut source)
    "Seq",  #643 (line in Coconut source)
    "ViewL",  #644 (line in Coconut source)
    "EmptyL",  #645 (line in Coconut source)
    "ConsL",  #646 (line in Coconut source)
    "ViewR",  #647 (line in Coconut source)
    "EmptyR",  #648 (line in Coconut source)
    "SnocR",  #649 (line in Coconut source)
    "empty",  #650 (line in Coconut source)
    "singleton",  #651 (line in Coconut source)
    "fromList",  #652 (line in Coconut source)
    "fromFunction",  #653 (line in Coconut source)
    "replicate",  #654 (line in Coconut source)
    "iterateN",  #655 (line in Coconut source)
    "unfoldr",  #656 (line in Coconut source)
    "cons",  #657 (line in Coconut source)
    "snoc",  #658 (line in Coconut source)
    "append",  #659 (line in Coconut source)
    "null",  #660 (line in Coconut source)
    "length",  #661 (line in Coconut source)
    "viewl",  #662 (line in Coconut source)
    "viewr",  #663 (line in Coconut source)
    "lookup",  #664 (line in Coconut source)
    "index",  #665 (line in Coconut source)
    "adjust",  #666 (line in Coconut source)
    "update",  #667 (line in Coconut source)
    "insertAt",  #668 (line in Coconut source)
    "deleteAt",  #669 (line in Coconut source)
    "take",  #670 (line in Coconut source)
    "drop",  #671 (line in Coconut source)
    "splitAt",  #672 (line in Coconut source)
    "chunksOf",  #673 (line in Coconut source)
    "reverse",  #674 (line in Coconut source)
    "intersperse",  #675 (line in Coconut source)
    "mapWithIndex",  #676 (line in Coconut source)
    "traverseWithIndex",  #677 (line in Coconut source)
    "foldlWithIndex",  #678 (line in Coconut source)
    "foldrWithIndex",  #679 (line in Coconut source)
    "filter_",  #680 (line in Coconut source)
    "partition",  #681 (line in Coconut source)
    "scanl",  #682 (line in Coconut source)
    "tails",  #683 (line in Coconut source)
    "inits",  #684 (line in Coconut source)
    "takeWhileL",  #685 (line in Coconut source)
    "dropWhileL",  #686 (line in Coconut source)
    "takeWhileR",  #687 (line in Coconut source)
    "dropWhileR",  #688 (line in Coconut source)
    "spanl",  #689 (line in Coconut source)
    "breakl",  #690 (line in Coconut source)
    "elemIndexL",  #691 (line in Coconut source)
    "findIndexL",  #692 (line in Coconut source)
    "elemIndicesL",  #693 (line in Coconut source)
    "sort",  #694 (line in Coconut source)
    "sortBy",  #695 (line in Coconut source)
    "sortOn",  #696 (line in Coconut source)
    "unstableSort",  #697 (line in Coconut source)
    "unstableSortBy",  #698 (line in Coconut source)
    "zip_",  #699 (line in Coconut source)
    "zipWith",  #700 (line in Coconut source)
    "unzip",  #701 (line in Coconut source)
    "replicateA",  #702 (line in Coconut source)
    "replicateM",  #703 (line in Coconut source)
    "cycleTaking",  #704 (line in Coconut source)
    "unfoldl",  #705 (line in Coconut source)
    "scanl1",  #706 (line in Coconut source)
    "scanr",  #707 (line in Coconut source)
    "scanr1",  #708 (line in Coconut source)
    "spanr",  #709 (line in Coconut source)
    "breakr",  #710 (line in Coconut source)
    "adjust_",  #711 (line in Coconut source)
    "findIndicesL",  #712 (line in Coconut source)
    "findIndicesR",  #713 (line in Coconut source)
    "findIndexR",  #714 (line in Coconut source)
    "elemIndexR",  #715 (line in Coconut source)
    "elemIndicesR",  #716 (line in Coconut source)
    "foldMapWithIndex",  #717 (line in Coconut source)
    "zip3",  #718 (line in Coconut source)
    "zipWith3",  #719 (line in Coconut source)
    "unzipWith",  #720 (line in Coconut source)
    "takeR",  #721 (line in Coconut source)
    "dropR",  #722 (line in Coconut source)
    "splitAtR",  #723 (line in Coconut source)
    "mapMaybe",  #724 (line in Coconut source)
    "unstableSortOn",  #725 (line in Coconut source)
    "zip4",  #726 (line in Coconut source)
    "zipWith4",  #727 (line in Coconut source)
    "fromArray", "_coconut_op_U3e_U3c"]  #728 (line in Coconut source)
