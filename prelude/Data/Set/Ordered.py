#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2fbe05ad

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Set/Ordered.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Set.Ordered (the ordered-containers package): sets that remember the order
that their elements were inserted in. Import it qualified:

    import prelude.Data.Set.Ordered as OSet
    from prelude.Data.Set.Ordered import operator >|, operator |<>

    words = OSet.fromList("the cat and the dog".split())
    toList(words)                         # ["the", "cat", "and", "dog"]
    toList(words >| "the")                # ["cat", "and", "dog", "the"]
    OSet.findIndex("and", words)          # Just(2)

Two sets with the same elements in different orders are different. Of Haskell's
operators, those that Coconut can write are the same: the pipe is on the side
of the set whose order wins. The others are

    x <| s          cons(x, s)              a new element goes first; an old one stays where it is
    s |> x          snoc(s, x)              a new element goes last; an old one stays where it is
    s1 |/\\ s2       intersectionL(s1, s2)   in s1's order
    s1 /\\| s2       intersectionR(s1, s2)   in s2's order
    s1 \\\\ s2       difference(s1, s2)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



if TYPE_CHECKING:  #24 (line in Coconut source)
    import typing as T  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    try:  #24 (line in Coconut source)
        T = _coconut.typing  #24 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #24 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #24 (line in Coconut source)

from prelude.base.show import showParen  #26 (line in Coconut source)
from prelude.base.show import showsPrec  #26 (line in Coconut source)
from prelude.base.show import showString  #26 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import nothing  #27 (line in Coconut source)
from prelude.Data.Map.Util import BiasL  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Data.Map.Util import BiasR  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Data.Map.Util import Index  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Data.Map.Util import _coconut_op_U7c_U3c  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Data.Map.Util import _coconut_op_U3e_U7c  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Data.Map.Util import _coconut_op_U7c_U3c_U3e  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.Data.Map.Util import _coconut_op_U3c_U3e_U7c  # NOQA (re-exported)  #29 (line in Coconut source)


# (type checkers take what a data type iterates over from its fields' types)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields_OSet(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.data_own.contains, _coconut.data_own.getitem, _coconut.typing.Tuple['_coconut_typevar_A_0', ...], _coconut.data_fields_of[_coconut.typing.Tuple['T.Any']], _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        __match_args__ = ('entries',)  #34 (line in Coconut source)
        def __new__(cls, entries: 'T.Any') -> 'OSet[_coconut.typing.Any]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def entries(self) -> 'T.Any':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields_OSet(_coconut.NamedTuple("OSet", [("entries", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
@derive_data_methods  #33 (line in Coconut source)
class OSet(_coconut_data_fields_OSet[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #34 (line in Coconut source)
    """
    data OSet a
    -- made by fromList, singleton, or empty; its field is a frozendict, whose
    --  keys are the elements, in order
    """  #39 (line in Coconut source)

    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('entries',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        entries: T.Any  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (entries,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    def __iter__(self) -> T.Iterator[_coconut_typevar_A_0]:  #41 (line in Coconut source)
        return iter(self.entries)  #41 (line in Coconut source)


    def __len__(self) -> int:  #43 (line in Coconut source)
        return len(self.entries)  #43 (line in Coconut source)


    def __bool__(self) -> bool:  #45 (line in Coconut source)
        return bool(self.entries)  #45 (line in Coconut source)


    def __getitem__(self, i: T.Any) -> T.Any:  #47 (line in Coconut source)
        return [*self.entries,][i]  #47 (line in Coconut source)


    def __contains__(self, x: T.Any) -> bool:  #49 (line in Coconut source)
        return x in self.entries  #49 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #51 (line in Coconut source)
        return ((isinstance)(other, OSet) and [*self,] == [*other,])  #52 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #55 (line in Coconut source)
        return not self == other  #55 (line in Coconut source)


    def __hash__(self) -> int:  #57 (line in Coconut source)
        return hash(tuple([*self,]))  #57 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #59 (line in Coconut source)
        return [*self,] < [*other,]  #59 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #61 (line in Coconut source)
        return [*self,] <= [*other,]  #61 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #63 (line in Coconut source)
        return [*self,] > [*other,]  #63 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #65 (line in Coconut source)
        return [*self,] >= [*other,]  #65 (line in Coconut source)


    def __repr__(self) -> str:  #67 (line in Coconut source)
        return f"fromList({[*self,]!r})"  #67 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __showsPrec__(self, d: int) -> _coconut.typing.Callable[[str], str]:  #69 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_base_compose(showsPrec(11, [*self,]), (showString("fromList "), 0, False)))  #70 (line in Coconut source)


    @staticmethod  #72 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def __fromList__(xs: T.List[T.Any]) -> OSet[T.Any]:  #73 (line in Coconut source)
        return _coconut_tail_call_of(fromList)(xs)  #73 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #75 (line in Coconut source)
        return [*self,]  #75 (line in Coconut source)

    # (for BiasL and BiasR)


    def _empty(self) -> T.Any:  #79 (line in Coconut source)
        return empty  #79 (line in Coconut source)


    @_coconut_tco  #81 (line in Coconut source)
    def _single(self, x: T.Any) -> T.Any:  #81 (line in Coconut source)
        return _coconut_tail_call_of(singleton)(x)  #81 (line in Coconut source)


    @_coconut_tco  #83 (line in Coconut source)
    def __unionWithL__(self, _func: T.Any, other: T.Any) -> T.Any:  #83 (line in Coconut source)
        return _coconut_tail_call_of(OSet)(  #83 (line in Coconut source)
            _coconut_frozendict({**self.entries, **other.entries}))  #84 (line in Coconut source)


    @_coconut_tco  #87 (line in Coconut source)
    def __unionWithR__(self, _func: T.Any, other: T.Any) -> T.Any:  #87 (line in Coconut source)
        return _coconut_tail_call_of(OSet)(  #87 (line in Coconut source)
            _coconut_frozendict({**difference(self, other).entries, **other.entries}))  #88 (line in Coconut source)


    # Making sets:


    #: empty :: OSet a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('entries',))  #87 (line in Coconut source)

empty: OSet[T.Any] = OSet(_coconut_frozendict())  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #99 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def singleton(x: _coconut_typevar_A_1) -> OSet[_coconut_typevar_A_1]:  #99 (line in Coconut source)
    """
    singleton :: a -> OSet a
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(fromList)([x,])  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #99 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def fromList(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> OSet[_coconut_typevar_A_2]:  #106 (line in Coconut source)
    """
    fromList :: Ord a => [a] -> OSet a
    -- an element that's there twice has its first place
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(OSet)(_coconut_frozendict({x: () for x in xs}))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #106 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #114 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def cons(x: _coconut_typevar_A_3, s: OSet[_coconut_typevar_A_3]) -> OSet[_coconut_typevar_A_3]:  #114 (line in Coconut source)
    """
    (<|) :: Ord a => a -> OSet a -> OSet a
    -- puts a new element first, and leaves an old one where it is
    """  #118 (line in Coconut source)
    if x in s:  #119 (line in Coconut source)
        return s  #119 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U7c_U3c))(x, s)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #114 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #122 (line in Coconut source)

@_coconut_tco  #126 (line in Coconut source)
def snoc(s: OSet[_coconut_typevar_A_4], x: _coconut_typevar_A_4) -> OSet[_coconut_typevar_A_4]:  #122 (line in Coconut source)
    """
    (|>) :: Ord a => OSet a -> a -> OSet a
    -- puts a new element last, and leaves an old one where it is
    """  #126 (line in Coconut source)
    if x in s:  #127 (line in Coconut source)
        return s  #127 (line in Coconut source)
    return _coconut_tail_call_of(OSet)(_coconut_frozendict({**s.entries, x: ()}))  #127 (line in Coconut source)


# Combining them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #122 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def difference(s1: OSet[_coconut_typevar_A_5], s2: OSet[T.Any]) -> OSet[_coconut_typevar_A_5]:  #133 (line in Coconut source)
    """
    (\\\\) :: Ord a => OSet a -> OSet a -> OSet a
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(filter)(lambda x: x not in s2, s1)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #133 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #140 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def intersectionL(s1: OSet[_coconut_typevar_A_6], s2: OSet[T.Any]) -> OSet[_coconut_typevar_A_6]:  #140 (line in Coconut source)
    """
    (|/\\) :: Ord a => OSet a -> OSet a -> OSet a
    -- in the first set's order
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(filter)((_coconut_complex_partial(_coconut_in, {1: s2}, 2, ())), s1)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionL)  #140 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #152 (line in Coconut source)
def intersectionR(s1: OSet[T.Any], s2: OSet[_coconut_typevar_A_7]) -> OSet[_coconut_typevar_A_7]:  #148 (line in Coconut source)
    """
    (/\\|) :: Ord a => OSet a -> OSet a -> OSet a
    -- in the second set's order
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(intersectionL)(s2, s1)  #153 (line in Coconut source)


# Changing them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionR)  #148 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #162 (line in Coconut source)
def delete(x: T.Any, s: OSet[_coconut_typevar_A_8]) -> OSet[_coconut_typevar_A_8]:  #159 (line in Coconut source)
    """
    delete :: Ord a => a -> OSet a -> OSet a
    """  #162 (line in Coconut source)
    if x in s:  #163 (line in Coconut source)
        return _coconut_tail_call_of(filter)((_coconut_complex_partial(_coconut.operator.ne, {1: x}, 2, ())), s)  #163 (line in Coconut source)
    return s  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #159 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_9], bool], s: OSet[_coconut_typevar_A_9]) -> OSet[_coconut_typevar_A_9]:  #166 (line in Coconut source)
    """
    filter :: Ord a => (a -> Bool) -> OSet a -> OSet a
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(fromList)((x for x in s if pred(x)))  #170 (line in Coconut source)


# Looking into them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #166 (line in Coconut source)


def null(s: OSet[T.Any]) -> bool:  #176 (line in Coconut source)
    """
    null :: OSet a -> Bool
    """  #179 (line in Coconut source)
    return not s  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #176 (line in Coconut source)


def size(s: OSet[T.Any]) -> int:  #183 (line in Coconut source)
    """
    size :: OSet a -> Int
    """  #186 (line in Coconut source)
    return len(s)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #183 (line in Coconut source)


def member(x: T.Any, s: OSet[T.Any]) -> bool:  #190 (line in Coconut source)
    """
    member :: Ord a => a -> OSet a -> Bool
    """  #193 (line in Coconut source)
    return x in s  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #190 (line in Coconut source)


def notMember(x: T.Any, s: OSet[T.Any]) -> bool:  #197 (line in Coconut source)
    """
    notMember :: Ord a => a -> OSet a -> Bool
    """  #200 (line in Coconut source)
    return x not in s  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #197 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def findIndex(x: T.Any, s: OSet[T.Any]) -> Maybe[Index]:  #204 (line in Coconut source)
    """
    findIndex :: Ord a => a -> OSet a -> Maybe Index
    """  #207 (line in Coconut source)
    if x in s:  #208 (line in Coconut source)
        return _coconut_tail_call_of(Just)([*s,].index(x))  #208 (line in Coconut source)
    return nothing  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #204 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #211 (line in Coconut source)

@_coconut_tco  #214 (line in Coconut source)
def elemAt(s: OSet[_coconut_typevar_A_10], i: Index) -> Maybe[_coconut_typevar_A_10]:  #211 (line in Coconut source)
    """
    elemAt :: OSet a -> Index -> Maybe a
    """  #214 (line in Coconut source)
    if 0 <= i < len(s):  #215 (line in Coconut source)
        return _coconut_tail_call_of(Just)([*s,][i])  #215 (line in Coconut source)
    return nothing  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemAt)  #211 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #218 (line in Coconut source)

def toAscList(s: OSet[_coconut_typevar_A_11]) -> _coconut.typing.Sequence[_coconut_typevar_A_11]:  #218 (line in Coconut source)
    """
    toAscList :: OSet a -> [a]
    -- in the elements' own order (toList gives them in the set's)
    """  #222 (line in Coconut source)
    return T.cast(T.Any, sorted)(s)  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAscList)  #218 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #226 (line in Coconut source)

def toSet(s: OSet[_coconut_typevar_A_12]) -> T.FrozenSet[_coconut_typevar_A_12]:  #226 (line in Coconut source)
    """
    toSet :: OSet a -> Set a
    """  #229 (line in Coconut source)
    return frozenset(s)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toSet)  #226 (line in Coconut source)


__all__ = ["_coconut_op_U7c_U3c", "_coconut_op_U3e_U7c", "_coconut_op_U3c_U3e_U7c", "_coconut_op_U7c_U3c_U3e",  #233 (line in Coconut source)
    "BiasL",  #238 (line in Coconut source)
    "BiasR",  #239 (line in Coconut source)
    "Index",  #240 (line in Coconut source)
    "OSet",  #241 (line in Coconut source)
    "empty",  #242 (line in Coconut source)
    "singleton",  #243 (line in Coconut source)
    "fromList",  #244 (line in Coconut source)
    "cons",  #245 (line in Coconut source)
    "snoc",  #246 (line in Coconut source)
    "difference",  #247 (line in Coconut source)
    "intersectionL",  #248 (line in Coconut source)
    "intersectionR",  #249 (line in Coconut source)
    "delete",  #250 (line in Coconut source)
    "filter",  #251 (line in Coconut source)
    "null",  #252 (line in Coconut source)
    "size",  #253 (line in Coconut source)
    "member",  #254 (line in Coconut source)
    "notMember",  #255 (line in Coconut source)
    "findIndex",  #256 (line in Coconut source)
    "elemAt",  #257 (line in Coconut source)
    "toAscList",  #258 (line in Coconut source)
    "toSet"]  #259 (line in Coconut source)
