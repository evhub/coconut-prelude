#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe024d6ae

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Data/Bimap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Bimap (the bimap package): maps that can be looked up in both directions,
as each value belongs to only one key.

    import prelude.Data.Bimap as Bimap

    codes = Bimap.fromList([("a", 1), ("b", 2)])
    Bimap.lookup("a", codes) == Just(1)
    Bimap.lookupR(2, codes) == Just("b")

The two sides are the left keys and the right keys, and a function whose name
ends in R works on the right ones. Inserting a pair deletes any others with
the same left key or the same right key.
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)

import prelude.Data.Map as _Map  #18 (line in Coconut source)
from prelude.Data.Map import _coconut_op_U21  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.Data.Map import _coconut_op_U21_U3f  # NOQA (re-exported)  #19 (line in Coconut source)
from prelude.base.foldable import foldr as _foldr  #20 (line in Coconut source)
from prelude.base.show import showParen  #21 (line in Coconut source)
from prelude.base.show import showString  #21 (line in Coconut source)
from prelude.base.show import showsPrec  #21 (line in Coconut source)
from prelude.base.show import ShowS  #21 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Nothing  #22 (line in Coconut source)
from prelude.base.types import error  #22 (line in Coconut source)



# (type checkers take what a data type iterates over from its fields' types)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Bimap(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #30 (line in Coconut source)
        __match_args__ = ('left', 'right')  #30 (line in Coconut source)
        def __new__(cls, left: 'T.Any', right: 'T.Any') -> 'Bimap[_coconut.typing.Any, _coconut.typing.Any]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def left(self) -> 'T.Any':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def right(self) -> 'T.Any':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Bimap(_coconut.typing.NamedTuple("Bimap", [("left", 'T.Any'), ("right", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
@derive_data_methods  #29 (line in Coconut source)
class Bimap(_coconut_data_fields_Bimap[_coconut_typevar_A_0, _coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0]):  #30 (line in Coconut source)
    """
    data Bimap a b
    -- a Data.Map in each direction
    """  #34 (line in Coconut source)

    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('left', 'right')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        left: T.Any  #30 (line in Coconut source)
        right: T.Any  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

    def __iter__(self) -> T.Iterator[(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_B_0])]:  #36 (line in Coconut source)
        return iter(self.left.items())  #36 (line in Coconut source)


    def __len__(self) -> int:  #38 (line in Coconut source)
        return len(self.left)  #38 (line in Coconut source)


    def __getitem__(self, x: T.Any) -> T.Any:  #40 (line in Coconut source)
        return self.left[x]  #40 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __at__(self, x: T.Any) -> _coconut_typevar_B_0:  #42 (line in Coconut source)
        return _coconut_tail_call_of(_found)("Left", "!", lookup(x, self))  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __atMaybe__(self, x: T.Any) -> Maybe[_coconut_typevar_B_0]:  #44 (line in Coconut source)
        return _coconut_tail_call_of(lookup)(x, self)  #44 (line in Coconut source)


    def __bool__(self) -> bool:  #46 (line in Coconut source)
        return bool(self.left)  #46 (line in Coconut source)


    def __contains__(self, x: T.Any) -> bool:  #48 (line in Coconut source)
        return x in self.left  #48 (line in Coconut source)


    def __eq__(self, other: T.Any) -> bool:  #50 (line in Coconut source)
        return (isinstance)(other, Bimap) and self.left == other.left  #50 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #52 (line in Coconut source)
        return not self == other  #52 (line in Coconut source)


    def __hash__(self) -> int:  #54 (line in Coconut source)
        return hash(self.left)  #54 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #56 (line in Coconut source)
        return toList(self) < toList(other)  #56 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #58 (line in Coconut source)
        return toList(self) <= toList(other)  #58 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #60 (line in Coconut source)
        return toList(self) > toList(other)  #60 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #62 (line in Coconut source)
        return toList(self) >= toList(other)  #62 (line in Coconut source)


    def __repr__(self) -> str:  #64 (line in Coconut source)
        return f"fromList({toList(self)!r})"  #64 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __showsPrec__(self, d: int) -> ShowS:  #66 (line in Coconut source)
        return _coconut_tail_call_of(showParen)(d > 10, _coconut_base_compose(showsPrec(11, toList(self)), (showString("fromList "), 0, False)))  #67 (line in Coconut source)


#: empty :: Bimap a b

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #67 (line in Coconut source)

empty: Bimap[T.Any, T.Any] = Bimap(_coconut_frozendict(), _coconut_frozendict())  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #74 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #74 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def twist(bi: Bimap[_coconut_typevar_A_1, _coconut_typevar_B_1]) -> Bimap[_coconut_typevar_B_1, _coconut_typevar_A_1]:  #74 (line in Coconut source)
    """
    twist :: Bimap a b -> Bimap b a
    -- swaps the two sides
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(Bimap)(bi.right, bi.left)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(twist)  #74 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #82 (line in Coconut source)

def twisted(func: _coconut.typing.Callable[[Bimap[_coconut_typevar_A_2, _coconut_typevar_B_2]], Bimap[_coconut_typevar_C_0, _coconut_typevar_D_0]]) -> _coconut.typing.Callable[[Bimap[_coconut_typevar_B_2, _coconut_typevar_A_2]], Bimap[_coconut_typevar_D_0, _coconut_typevar_C_0]]:  #82 (line in Coconut source)
    """
    twisted :: (Bimap a b -> Bimap a b) -> Bimap b a -> Bimap b a
    -- makes a function work on the other sides
    """  #86 (line in Coconut source)
    return _coconut_base_compose(twist, (func, 0, False), (twist, 0, False))  #87 (line in Coconut source)


# Querying:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(twisted)  #82 (line in Coconut source)


def null(bi: Bimap[T.Any, T.Any]) -> bool:  #93 (line in Coconut source)
    """
    null :: Bimap a b -> Bool
    """  #96 (line in Coconut source)
    return not bi  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #93 (line in Coconut source)


def size(bi: Bimap[T.Any, T.Any]) -> int:  #100 (line in Coconut source)
    """
    size :: Bimap a b -> Int
    """  #103 (line in Coconut source)
    return len(bi)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #100 (line in Coconut source)


def member(x: T.Any, bi: Bimap[T.Any, T.Any]) -> bool:  #107 (line in Coconut source)
    """
    member :: (Ord a, Ord b) => a -> Bimap a b -> Bool
    """  #110 (line in Coconut source)
    return x in bi.left  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #107 (line in Coconut source)


def memberR(y: T.Any, bi: Bimap[T.Any, T.Any]) -> bool:  #114 (line in Coconut source)
    """
    memberR :: (Ord a, Ord b) => b -> Bimap a b -> Bool
    """  #117 (line in Coconut source)
    return y in bi.right  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(memberR)  #114 (line in Coconut source)


def notMember(x: T.Any, bi: Bimap[T.Any, T.Any]) -> bool:  #121 (line in Coconut source)
    """
    notMember :: (Ord a, Ord b) => a -> Bimap a b -> Bool
    """  #124 (line in Coconut source)
    return x not in bi.left  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #121 (line in Coconut source)


def notMemberR(y: T.Any, bi: Bimap[T.Any, T.Any]) -> bool:  #128 (line in Coconut source)
    """
    notMemberR :: (Ord a, Ord b) => b -> Bimap a b -> Bool
    """  #131 (line in Coconut source)
    return y not in bi.right  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMemberR)  #128 (line in Coconut source)


def pairMember(pair: (_coconut.typing.Tuple[T.Any, T.Any]), bi: Bimap[T.Any, T.Any]) -> bool:  #135 (line in Coconut source)
    """
    pairMember :: (Ord a, Ord b) => (a, b) -> Bimap a b -> Bool
    -- whether the two keys belong to each other
    """  #139 (line in Coconut source)
    return lookup(pair[0], bi) == Just(pair[1])  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairMember)  #135 (line in Coconut source)


def pairNotMember(pair: (_coconut.typing.Tuple[T.Any, T.Any]), bi: Bimap[T.Any, T.Any]) -> bool:  #143 (line in Coconut source)
    """
    pairNotMember :: (Ord a, Ord b) => (a, b) -> Bimap a b -> Bool
    """  #146 (line in Coconut source)
    return not pairMember(pair, bi)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pairNotMember)  #143 (line in Coconut source)


_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #150 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def lookup(x: T.Any, bi: Bimap[T.Any, _coconut_typevar_B_3]) -> Maybe[_coconut_typevar_B_3]:  #150 (line in Coconut source)
    """
    lookup :: (Ord a, Ord b) => a -> Bimap a b -> Maybe b
    -- (in any MonadThrow in Haskell)
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(_Map.lookup)(x, bi.left)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #150 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #158 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def lookupR(y: T.Any, bi: Bimap[_coconut_typevar_A_3, T.Any]) -> Maybe[_coconut_typevar_A_3]:  #158 (line in Coconut source)
    """
    lookupR :: (Ord a, Ord b) => b -> Bimap a b -> Maybe a
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(_Map.lookup)(y, bi.right)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupR)  #158 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def _found(side: str, op: str, key: Maybe[T.Any]) -> T.Any:  #165 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #168 (line in Coconut source)
        if _coconut.isinstance(key, Just):  #167 (line in Coconut source)
            _coconut_case_key_0 = _coconut.fields_of(Just)(key)[0]  #167 (line in Coconut source)
            return _coconut_case_key_0  #167 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #168 (line in Coconut source)
        if _coconut.is_instance(key, _coconut_case_instance_0):  #168 (line in Coconut source)
            return error(f"Data.Bimap.({op}): {side} key not found")  #168 (line in Coconut source)


        raise _coconut.NotImplementedError  #165 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(side: str, op: str, key: Maybe[T.Any]) -> None:  #165 (line in Coconut source)
        if _coconut.isinstance(key, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(key, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #165 (line in Coconut source)
            pass  #165 (line in Coconut source)
        else:  #165 (line in Coconut source)
            _coconut.match_must_be_total(key)  #165 (line in Coconut source)

else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('3 side, op, key', {"side": 'str', "op": 'str', "key": 'Maybe[T.Any]', "return": 'T.Any'})  #166 (line in Coconut source)
    def _found(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if not _coconut_match_check_0:  #167 (line in Coconut source)
            if _coconut_match_args_len == 3:  #167 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just):  #167 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #167 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_1[0]  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_0 = True  #167 (line in Coconut source)
            if _coconut_match_check_0:  #167 (line in Coconut source)
                key = _coconut_match_set_name_key  #167 (line in Coconut source)

                return key  #167 (line in Coconut source)

        if not _coconut_match_check_0:  #168 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("side" not in _coconut_match_kwargs) and ("op" not in _coconut_match_kwargs):  #168 (line in Coconut source)
                _coconut_match_set_name_side = _coconut_match_args[0]  #168 (line in Coconut source)
                _coconut_match_set_name_op = _coconut_match_args[1]  #168 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #168 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing):  #168 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #168 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #168 (line in Coconut source)
                        if not _coconut_match_kwargs:  #168 (line in Coconut source)
                            _coconut_match_check_0 = True  #168 (line in Coconut source)
            if _coconut_match_check_0:  #168 (line in Coconut source)
                side = _coconut_match_set_name_side  #168 (line in Coconut source)
                op = _coconut_match_set_name_op  #168 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"Data.Bimap.({op}): {side} key not found")  #168 (line in Coconut source)



        if _coconut_match_check_0 is False:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _found:', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)




@_coconut_tco  #171 (line in Coconut source)
def _coconut_op_U21_U3e(bi: Bimap[T.Any, T.Any], y: T.Any):  #171 (line in Coconut source)
    """
    (!>) :: (Ord a, Ord b) => Bimap a b -> b -> a
    -- the left key for y; raises an ErrorCall if there isn't one
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(_found)("Right", "!>", lookupR(y, bi))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U3e)  #171 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def _coconut_op_U21_U3f_U3e(bi: Bimap[T.Any, T.Any], y: T.Any):  #179 (line in Coconut source)
    """
    (!?>) :: (Ord a, Ord b) => Bimap a b -> b -> Maybe a
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(lookupR)(y, bi)  #183 (line in Coconut source)


# Inserting and deleting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U21_U3f_U3e)  #179 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #189 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def singleton(x: _coconut_typevar_A_4, y: _coconut_typevar_B_4) -> Bimap[_coconut_typevar_A_4, _coconut_typevar_B_4]:  #189 (line in Coconut source)
    """
    singleton :: a -> b -> Bimap a b
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(Bimap)(_coconut_frozendict({x: y}), _coconut_frozendict({y: x}))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #189 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #196 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #196 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def insert(x: _coconut_typevar_A_5, y: _coconut_typevar_B_5, bi: Bimap[_coconut_typevar_A_5, _coconut_typevar_B_5]) -> Bimap[_coconut_typevar_A_5, _coconut_typevar_B_5]:  #196 (line in Coconut source)
    """
    insert :: (Ord a, Ord b) => a -> b -> Bimap a b -> Bimap a b
    -- deletes any pairs that x or y was in
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of((_added))(x, y,  #201 (line in Coconut source)
        (deleteR)(y,  #204 (line in Coconut source)
        (delete)(x, bi)))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #196 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _added(x: T.Any, y: T.Any, bi: Bimap) -> Bimap:  #209 (line in Coconut source)
    return _coconut_tail_call_of(Bimap)(_Map.insert(x, y, bi.left), _Map.insert(y, x, bi.right))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_added)  #209 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #213 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #213 (line in Coconut source)

@_coconut_tco  #213 (line in Coconut source)
def tryInsert(x: _coconut_typevar_A_6, y: _coconut_typevar_B_6, bi: Bimap[_coconut_typevar_A_6, _coconut_typevar_B_6]) -> Bimap[_coconut_typevar_A_6, _coconut_typevar_B_6]:  #213 (line in Coconut source)
    """
    tryInsert :: (Ord a, Ord b) => a -> b -> Bimap a b -> Bimap a b
    -- does nothing if x or y is there already
    """  #217 (line in Coconut source)
    if x in bi.left or y in bi.right:  #218 (line in Coconut source)
        return bi  #218 (line in Coconut source)
    return _coconut_tail_call_of(_added)(x, y, bi)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryInsert)  #213 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #221 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #221 (line in Coconut source)

@_coconut_tco  #221 (line in Coconut source)
def delete(x: T.Any, bi: Bimap[_coconut_typevar_A_7, _coconut_typevar_B_7]) -> Bimap[_coconut_typevar_A_7, _coconut_typevar_B_7]:  #221 (line in Coconut source)
    """
    delete :: (Ord a, Ord b) => a -> Bimap a b -> Bimap a b
    -- deletes a left key, and the right key that belongs to it
    """  #225 (line in Coconut source)
    if x in bi.left:  #226 (line in Coconut source)
        return _coconut_tail_call_of(Bimap)(_Map.delete(x, bi.left), _Map.delete(bi.left[x], bi.right))  #226 (line in Coconut source)
    return bi  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #221 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #229 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #229 (line in Coconut source)
def deleteR(y: T.Any, bi: Bimap[_coconut_typevar_A_8, _coconut_typevar_B_8]) -> Bimap[_coconut_typevar_A_8, _coconut_typevar_B_8]:  #229 (line in Coconut source)
    """
    deleteR :: (Ord a, Ord b) => b -> Bimap a b -> Bimap a b
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of((twisted(_coconut_partial(delete, y))))(bi)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteR)  #229 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #236 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #236 (line in Coconut source)
def adjust(func: _coconut.typing.Callable[[_coconut_typevar_B_9], _coconut_typevar_B_9], x: T.Any, bi: Bimap[_coconut_typevar_A_9, _coconut_typevar_B_9]) -> Bimap[_coconut_typevar_A_9, _coconut_typevar_B_9]:  #236 (line in Coconut source)
    """
    adjust :: (Ord a, Ord b) => (b -> b) -> a -> Bimap a b -> Bimap a b
    -- changes the right key that belongs to x
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(update)(_coconut_base_compose(func, (Just, 0, False)), x, bi)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #236 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #244 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #244 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def adjustR(func: _coconut.typing.Callable[[_coconut_typevar_A_10], _coconut_typevar_A_10], y: T.Any, bi: Bimap[_coconut_typevar_A_10, _coconut_typevar_B_10]) -> Bimap[_coconut_typevar_A_10, _coconut_typevar_B_10]:  #244 (line in Coconut source)
    """
    adjustR :: (Ord a, Ord b) => (a -> a) -> b -> Bimap a b -> Bimap a b
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of((twisted(_coconut_partial(adjust, func, y))))(bi)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustR)  #244 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #251 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #251 (line in Coconut source)

@_coconut_tco  #251 (line in Coconut source)
def adjustWithKey(func: _coconut.typing.Callable[[_coconut_typevar_A_11, _coconut_typevar_B_11], _coconut_typevar_B_11], x: T.Any, bi: Bimap[_coconut_typevar_A_11, _coconut_typevar_B_11]) -> Bimap[_coconut_typevar_A_11, _coconut_typevar_B_11]:  #251 (line in Coconut source)
    """
    adjustWithKey :: (Ord a, Ord b) => (a -> b -> b) -> a -> Bimap a b -> Bimap a b
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(_coconut_partial(func, x), x, bi)  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustWithKey)  #251 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #258 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #258 (line in Coconut source)

@_coconut_tco  #258 (line in Coconut source)
def adjustWithKeyR(func: _coconut.typing.Callable[[_coconut_typevar_B_12, _coconut_typevar_A_12], _coconut_typevar_A_12], y: T.Any, bi: Bimap[_coconut_typevar_A_12, _coconut_typevar_B_12]) -> Bimap[_coconut_typevar_A_12, _coconut_typevar_B_12]:  #258 (line in Coconut source)
    """
    adjustWithKeyR :: (Ord a, Ord b) => (b -> a -> a) -> b -> Bimap a b -> Bimap a b
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of((twisted(_coconut_partial(adjustWithKey, func, y))))(bi)  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustWithKeyR)  #258 (line in Coconut source)


if TYPE_CHECKING:  #265 (line in Coconut source)
    _coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #265 (line in Coconut source)
    _coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    def update(func: _coconut.typing.Callable[[_coconut_typevar_B_13], Maybe[_coconut_typevar_B_13]], x: T.Any, bi: Bimap[_coconut_typevar_A_13, _coconut_typevar_B_13]) -> Bimap[_coconut_typevar_A_13, _coconut_typevar_B_13]:  #265 (line in Coconut source)
        """
    update :: (Ord a, Ord b) => (b -> Maybe b) -> a -> Bimap a b -> Bimap a b
    -- changes the right key that belongs to x, or deletes the pair if func
    --  gives Nothing
    """  #265 (line in Coconut source)

        _coconut_case_x_0 = x  #272 (line in Coconut source)
        if _coconut_case_x_0 in bi.left:  #272 (line in Coconut source)
            _coconut_case_match_to_0 = func(bi.left[_coconut_case_x_0])  #273 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #273 (line in Coconut source)
            if TYPE_CHECKING:  #273 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #273 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #273 (line in Coconut source)
                y = _coconut_sentinel  #273 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just):  #273 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #273 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #273 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_4[0]  #273 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #273 (line in Coconut source)
            if _coconut_case_match_check_0:  #273 (line in Coconut source)
                y = _coconut_match_set_name_y  #273 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #273 (line in Coconut source)
                return insert(_coconut_case_x_0, y, bi)  #273 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #274 (line in Coconut source)
                if TYPE_CHECKING:  #274 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #274 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #274 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #274 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #274 (line in Coconut source)
                    return delete(_coconut_case_x_0, bi)  #274 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #272 (line in Coconut source)
                if TYPE_CHECKING:  #272 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #272 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #272 (line in Coconut source)
                        _coconut.match_already_handled()  #272 (line in Coconut source)
                    else:  #272 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_case_match_to_0)  #272 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_case_match_to_0)  #272 (line in Coconut source)

            raise _coconut_MatchError('case(func, x, bi if x in bi.left) = match func(bi.left[x]):', _coconut_case_match_to_0)  #272 (line in Coconut source)

        return bi  #275 (line in Coconut source)


else:  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    @_coconut_match_params('0 func, x, bi', {"x": 'T.Any'})  #270 (line in Coconut source)
    def update(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #265 (line in Coconut source)
        """
    update :: (Ord a, Ord b) => (b -> Maybe b) -> a -> Bimap a b -> Bimap a b
    -- changes the right key that belongs to x, or deletes the pair if func
    --  gives Nothing
    """  #265 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #265 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #265 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #265 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #265 (line in Coconut source)
        if not _coconut_match_check_1:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #272 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("bi" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #272 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #272 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("bi")  #272 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6  #272 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #272 (line in Coconut source)
                _coconut_match_set_name_bi = _coconut_match_temp_8  #272 (line in Coconut source)
                if not _coconut_match_kwargs:  #272 (line in Coconut source)
                    _coconut_match_check_1 = True  #272 (line in Coconut source)
            if _coconut_match_check_1:  #272 (line in Coconut source)
                func = _coconut_match_set_name_func  #272 (line in Coconut source)
                x = _coconut_match_set_name_x  #272 (line in Coconut source)
                bi = _coconut_match_set_name_bi  #272 (line in Coconut source)
                if x in bi.left:  #272 (line in Coconut source)

                    _coconut_case_match_to_0 = func(bi.left[x])  #273 (line in Coconut source)
                    _coconut_case_match_check_0 = False  # type: _coconut.bool  #273 (line in Coconut source)
                    if TYPE_CHECKING:  #273 (line in Coconut source)
                        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #273 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_sentinel  #273 (line in Coconut source)
                        y = _coconut_sentinel  #273 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #273 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #273 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #273 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_4[0]  #273 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #273 (line in Coconut source)
                    if _coconut_case_match_check_0:  #273 (line in Coconut source)
                        y = _coconut_match_set_name_y  #273 (line in Coconut source)
                    if _coconut_case_match_check_0 is True:  #273 (line in Coconut source)
                        return _coconut_tail_call_of(insert)(x, y, bi)  #273 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #274 (line in Coconut source)
                        if TYPE_CHECKING:  #274 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #274 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #274 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #274 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #274 (line in Coconut source)
                        if _coconut_case_match_check_0 is True:  #274 (line in Coconut source)
                            return _coconut_tail_call_of(delete)(x, bi)  #274 (line in Coconut source)
                    if _coconut_case_match_check_0 is False:  #272 (line in Coconut source)
                        if TYPE_CHECKING:  #272 (line in Coconut source)
                            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #272 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #272 (line in Coconut source)
                                _coconut.match_already_handled()  #272 (line in Coconut source)
                            else:  #272 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_0)  #272 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_0)  #272 (line in Coconut source)

                    raise _coconut_MatchError('case(func, x, bi if x in bi.left) = match func(bi.left[x]):', _coconut_case_match_to_0)  #272 (line in Coconut source)

                else:  #272 (line in Coconut source)
                    _coconut_match_check_1 = False  #272 (line in Coconut source)

        if not _coconut_match_check_1:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("bi" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("bi")  #275 (line in Coconut source)
                _coconut_match_set_name_bi = _coconut_match_temp_9  #275 (line in Coconut source)
                if not _coconut_match_kwargs:  #275 (line in Coconut source)
                    _coconut_match_check_1 = True  #275 (line in Coconut source)
            if _coconut_match_check_1:  #275 (line in Coconut source)
                bi = _coconut_match_set_name_bi  #275 (line in Coconut source)

                return bi  #275 (line in Coconut source)



        if _coconut_match_check_1 is False:  #265 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def update[A, B]:', _coconut_match_args, _coconut_match_kwargs)  #265 (line in Coconut source)




_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #278 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #278 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def updateR(func: _coconut.typing.Callable[[_coconut_typevar_A_14], Maybe[_coconut_typevar_A_14]], y: T.Any, bi: Bimap[_coconut_typevar_A_14, _coconut_typevar_B_14]) -> Bimap[_coconut_typevar_A_14, _coconut_typevar_B_14]:  #278 (line in Coconut source)
    """
    updateR :: (Ord a, Ord b) => (a -> Maybe a) -> b -> Bimap a b -> Bimap a b
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of((twisted(_coconut_partial(update, func, y))))(bi)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateR)  #278 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #285 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #285 (line in Coconut source)

@_coconut_tco  #285 (line in Coconut source)
def updateWithKey(func: _coconut.typing.Callable[[_coconut_typevar_A_15, _coconut_typevar_B_15], Maybe[_coconut_typevar_B_15]], x: T.Any, bi: Bimap[_coconut_typevar_A_15, _coconut_typevar_B_15]) -> Bimap[_coconut_typevar_A_15, _coconut_typevar_B_15]:  #285 (line in Coconut source)
    """
    updateWithKey :: (Ord a, Ord b) => (a -> b -> Maybe b) -> a -> Bimap a b -> Bimap a b
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(update)(_coconut_partial(func, x), x, bi)  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWithKey)  #285 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #292 (line in Coconut source)
_coconut_typevar_B_16 = _coconut.typing.TypeVar("_coconut_typevar_B_16", infer_variance=True)  #292 (line in Coconut source)

@_coconut_tco  #292 (line in Coconut source)
def updateWithKeyR(func: _coconut.typing.Callable[[_coconut_typevar_B_16, _coconut_typevar_A_16], Maybe[_coconut_typevar_A_16]], y: T.Any, bi: Bimap[_coconut_typevar_A_16, _coconut_typevar_B_16]) -> Bimap[_coconut_typevar_A_16, _coconut_typevar_B_16]:  #292 (line in Coconut source)
    """
    updateWithKeyR :: (Ord a, Ord b) => (b -> a -> Maybe a) -> b -> Bimap a b -> Bimap a b
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of((twisted(_coconut_partial(updateWithKey, func, y))))(bi)  #296 (line in Coconut source)


# The smallest and largest keys:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWithKeyR)  #292 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #302 (line in Coconut source)
_coconut_typevar_B_17 = _coconut.typing.TypeVar("_coconut_typevar_B_17", infer_variance=True)  #302 (line in Coconut source)

@_coconut_tco  #302 (line in Coconut source)
def _nonempty(name: str, bi: Bimap[_coconut_typevar_A_17, _coconut_typevar_B_17]) -> T.Mapping[_coconut_typevar_A_17, _coconut_typevar_B_17]:  #302 (line in Coconut source)
    if bi:  #303 (line in Coconut source)
        return bi.left  #303 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"Data.Bimap.{name}: empty bimap")  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty)  #302 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #306 (line in Coconut source)
_coconut_typevar_B_18 = _coconut.typing.TypeVar("_coconut_typevar_B_18", infer_variance=True)  #306 (line in Coconut source)

@_coconut_tco  #306 (line in Coconut source)
def findMin(bi: Bimap[_coconut_typevar_A_18, _coconut_typevar_B_18]) -> (_coconut.typing.Tuple[_coconut_typevar_A_18, _coconut_typevar_B_18]):  #306 (line in Coconut source)
    """
    findMin :: Bimap a b -> (a, b)
    -- the pair with the smallest left key
    """  #310 (line in Coconut source)
    return _coconut_tail_call_of(_Map.findMin)(_nonempty("findMin", bi))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMin)  #306 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #314 (line in Coconut source)
_coconut_typevar_B_19 = _coconut.typing.TypeVar("_coconut_typevar_B_19", infer_variance=True)  #314 (line in Coconut source)

@_coconut_tco  #314 (line in Coconut source)
def findMinR(bi: Bimap[_coconut_typevar_A_19, _coconut_typevar_B_19]) -> (_coconut.typing.Tuple[_coconut_typevar_B_19, _coconut_typevar_A_19]):  #314 (line in Coconut source)
    """
    findMinR :: Bimap a b -> (b, a)
    -- the pair with the smallest right key, with that first
    """  #318 (line in Coconut source)
    return _coconut_tail_call_of(findMin)(twist(bi))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMinR)  #314 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #322 (line in Coconut source)
_coconut_typevar_B_20 = _coconut.typing.TypeVar("_coconut_typevar_B_20", infer_variance=True)  #322 (line in Coconut source)

@_coconut_tco  #322 (line in Coconut source)
def findMax(bi: Bimap[_coconut_typevar_A_20, _coconut_typevar_B_20]) -> (_coconut.typing.Tuple[_coconut_typevar_A_20, _coconut_typevar_B_20]):  #322 (line in Coconut source)
    """
    findMax :: Bimap a b -> (a, b)
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(_Map.findMax)(_nonempty("findMax", bi))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMax)  #322 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #329 (line in Coconut source)
_coconut_typevar_B_21 = _coconut.typing.TypeVar("_coconut_typevar_B_21", infer_variance=True)  #329 (line in Coconut source)

@_coconut_tco  #329 (line in Coconut source)
def findMaxR(bi: Bimap[_coconut_typevar_A_21, _coconut_typevar_B_21]) -> (_coconut.typing.Tuple[_coconut_typevar_B_21, _coconut_typevar_A_21]):  #329 (line in Coconut source)
    """
    findMaxR :: Bimap a b -> (b, a)
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(findMax)(twist(bi))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMaxR)  #329 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #336 (line in Coconut source)
_coconut_typevar_B_22 = _coconut.typing.TypeVar("_coconut_typevar_B_22", infer_variance=True)  #336 (line in Coconut source)

def deleteFindMin(bi: Bimap[_coconut_typevar_A_22, _coconut_typevar_B_22]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut_typevar_A_22, _coconut_typevar_B_22]), Bimap[_coconut_typevar_A_22, _coconut_typevar_B_22]]):  #336 (line in Coconut source)
    """
    deleteFindMin :: Bimap a b -> ((a, b), Bimap a b)
    """  #339 (line in Coconut source)
    _coconut_where_found_0 = findMin(bi)  #341 (line in Coconut source)


    return (_coconut_where_found_0, delete(_coconut_where_found_0[0], bi))  #340 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMin)  #336 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #344 (line in Coconut source)
_coconut_typevar_B_23 = _coconut.typing.TypeVar("_coconut_typevar_B_23", infer_variance=True)  #344 (line in Coconut source)

def deleteFindMinR(bi: Bimap[_coconut_typevar_A_23, _coconut_typevar_B_23]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut_typevar_B_23, _coconut_typevar_A_23]), Bimap[_coconut_typevar_A_23, _coconut_typevar_B_23]]):  #344 (line in Coconut source)
    """
    deleteFindMinR :: Bimap a b -> ((b, a), Bimap a b)
    """  #347 (line in Coconut source)
    _coconut_where_found_1 = findMinR(bi)  #349 (line in Coconut source)


    return (_coconut_where_found_1, deleteR(_coconut_where_found_1[0], bi))  #348 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMinR)  #344 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #352 (line in Coconut source)
_coconut_typevar_B_24 = _coconut.typing.TypeVar("_coconut_typevar_B_24", infer_variance=True)  #352 (line in Coconut source)

def deleteFindMax(bi: Bimap[_coconut_typevar_A_24, _coconut_typevar_B_24]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut_typevar_A_24, _coconut_typevar_B_24]), Bimap[_coconut_typevar_A_24, _coconut_typevar_B_24]]):  #352 (line in Coconut source)
    """
    deleteFindMax :: Bimap a b -> ((a, b), Bimap a b)
    """  #355 (line in Coconut source)
    _coconut_where_found_2 = findMax(bi)  #357 (line in Coconut source)


    return (_coconut_where_found_2, delete(_coconut_where_found_2[0], bi))  #356 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMax)  #352 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #360 (line in Coconut source)
_coconut_typevar_B_25 = _coconut.typing.TypeVar("_coconut_typevar_B_25", infer_variance=True)  #360 (line in Coconut source)

def deleteFindMaxR(bi: Bimap[_coconut_typevar_A_25, _coconut_typevar_B_25]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[_coconut_typevar_B_25, _coconut_typevar_A_25]), Bimap[_coconut_typevar_A_25, _coconut_typevar_B_25]]):  #360 (line in Coconut source)
    """
    deleteFindMaxR :: Bimap a b -> ((b, a), Bimap a b)
    """  #363 (line in Coconut source)
    _coconut_where_found_3 = findMaxR(bi)  #365 (line in Coconut source)


    return (_coconut_where_found_3, deleteR(_coconut_where_found_3[0], bi))  #364 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMaxR)  #360 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #368 (line in Coconut source)
_coconut_typevar_B_26 = _coconut.typing.TypeVar("_coconut_typevar_B_26", infer_variance=True)  #368 (line in Coconut source)

def deleteMin(bi: Bimap[_coconut_typevar_A_26, _coconut_typevar_B_26]) -> Bimap[_coconut_typevar_A_26, _coconut_typevar_B_26]:  #368 (line in Coconut source)
    """
    deleteMin :: Bimap a b -> Bimap a b
    """  #371 (line in Coconut source)
    return deleteFindMin(bi)[1]  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMin)  #368 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #375 (line in Coconut source)
_coconut_typevar_B_27 = _coconut.typing.TypeVar("_coconut_typevar_B_27", infer_variance=True)  #375 (line in Coconut source)

def deleteMinR(bi: Bimap[_coconut_typevar_A_27, _coconut_typevar_B_27]) -> Bimap[_coconut_typevar_A_27, _coconut_typevar_B_27]:  #375 (line in Coconut source)
    """
    deleteMinR :: Bimap a b -> Bimap a b
    """  #378 (line in Coconut source)
    return deleteFindMinR(bi)[1]  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMinR)  #375 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #382 (line in Coconut source)
_coconut_typevar_B_28 = _coconut.typing.TypeVar("_coconut_typevar_B_28", infer_variance=True)  #382 (line in Coconut source)

def deleteMax(bi: Bimap[_coconut_typevar_A_28, _coconut_typevar_B_28]) -> Bimap[_coconut_typevar_A_28, _coconut_typevar_B_28]:  #382 (line in Coconut source)
    """
    deleteMax :: Bimap a b -> Bimap a b
    """  #385 (line in Coconut source)
    return deleteFindMax(bi)[1]  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMax)  #382 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #389 (line in Coconut source)
_coconut_typevar_B_29 = _coconut.typing.TypeVar("_coconut_typevar_B_29", infer_variance=True)  #389 (line in Coconut source)

def deleteMaxR(bi: Bimap[_coconut_typevar_A_29, _coconut_typevar_B_29]) -> Bimap[_coconut_typevar_A_29, _coconut_typevar_B_29]:  #389 (line in Coconut source)
    """
    deleteMaxR :: Bimap a b -> Bimap a b
    """  #392 (line in Coconut source)
    return deleteFindMaxR(bi)[1]  #393 (line in Coconut source)


# Filtering, mapping, and folding:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMaxR)  #389 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #399 (line in Coconut source)
_coconut_typevar_B_30 = _coconut.typing.TypeVar("_coconut_typevar_B_30", infer_variance=True)  #399 (line in Coconut source)

@_coconut_tco  #399 (line in Coconut source)
def filter(pred: _coconut.typing.Callable[[_coconut_typevar_A_30, _coconut_typevar_B_30], bool], bi: Bimap[_coconut_typevar_A_30, _coconut_typevar_B_30]) -> Bimap[_coconut_typevar_A_30, _coconut_typevar_B_30]:  #399 (line in Coconut source)
    """
    filter :: (a -> b -> Bool) -> Bimap a b -> Bimap a b
    """  #402 (line in Coconut source)
    return _coconut_tail_call_of(_from_unique)((pair for pair in bi.left.items() if pred(*pair)))  #403 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #399 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def _from_unique(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> Bimap:  #406 (line in Coconut source)
    """fromList, for pairs with all different keys on both sides."""  #407 (line in Coconut source)
    _coconut_where_items_0 = list(pairs)  #409 (line in Coconut source)


    return _coconut_tail_call_of(Bimap)(_Map.fromList(_coconut_where_items_0), _Map.fromList(((y, x) for x, y in _coconut_where_items_0)))  #408 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_unique)  #406 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #412 (line in Coconut source)
_coconut_typevar_B_31 = _coconut.typing.TypeVar("_coconut_typevar_B_31", infer_variance=True)  #412 (line in Coconut source)

def partition(pred: _coconut.typing.Callable[[_coconut_typevar_A_31, _coconut_typevar_B_31], bool], bi: Bimap[_coconut_typevar_A_31, _coconut_typevar_B_31]) -> (_coconut.typing.Tuple[Bimap[_coconut_typevar_A_31, _coconut_typevar_B_31], Bimap[_coconut_typevar_A_31, _coconut_typevar_B_31]]):  #412 (line in Coconut source)
    """
    partition :: (a -> b -> Bool) -> Bimap a b -> (Bimap a b, Bimap a b)
    """  #415 (line in Coconut source)
    return (filter(pred, bi), filter(lambda x, y: not pred(x, y), bi))  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #412 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #419 (line in Coconut source)
_coconut_typevar_B_32 = _coconut.typing.TypeVar("_coconut_typevar_B_32", infer_variance=True)  #419 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #419 (line in Coconut source)

@_coconut_tco  #419 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_32], _coconut_typevar_C_1], bi: Bimap[_coconut_typevar_A_32, _coconut_typevar_B_32]) -> Bimap[_coconut_typevar_C_1, _coconut_typevar_B_32]:  #419 (line in Coconut source)
    """
    map :: Ord c => (a -> c) -> Bimap a b -> Bimap c b
    -- over the left keys (if func makes two of them the same, the pair of the
    --  larger one stays; in Haskell, the result is then invalid)
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(((func(x), y) for x, y in bi.left.items()))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #419 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #428 (line in Coconut source)
_coconut_typevar_B_33 = _coconut.typing.TypeVar("_coconut_typevar_B_33", infer_variance=True)  #428 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #428 (line in Coconut source)

@_coconut_tco  #428 (line in Coconut source)
def mapR(func: _coconut.typing.Callable[[_coconut_typevar_B_33], _coconut_typevar_C_2], bi: Bimap[_coconut_typevar_A_33, _coconut_typevar_B_33]) -> Bimap[_coconut_typevar_A_33, _coconut_typevar_C_2]:  #428 (line in Coconut source)
    """
    mapR :: Ord c => (b -> c) -> Bimap a b -> Bimap a c
    -- over the right keys
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of((twisted(_coconut_builtin_partial(map, func))))(bi)  #433 (line in Coconut source)


#: mapMonotonic :: (a -> c) -> Bimap a b -> Bimap c b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapR)  #428 (line in Coconut source)


mapMonotonic = map  #437 (line in Coconut source)
#: mapMonotonicR :: (b -> c) -> Bimap a b -> Bimap a c
mapMonotonicR = mapR  #439 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #442 (line in Coconut source)
_coconut_typevar_B_34 = _coconut.typing.TypeVar("_coconut_typevar_B_34", infer_variance=True)  #442 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #442 (line in Coconut source)

@_coconut_tco  #442 (line in Coconut source)
def fold(func: _coconut.typing.Callable[[_coconut_typevar_A_34, _coconut_typevar_B_34, _coconut_typevar_C_3], _coconut_typevar_C_3], z: _coconut_typevar_C_3, bi: Bimap[_coconut_typevar_A_34, _coconut_typevar_B_34]) -> _coconut_typevar_C_3:  #442 (line in Coconut source)
    """
    fold :: (a -> b -> c -> c) -> c -> Bimap a b -> c
    -- a right fold over the pairs, in order of the left keys
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of(_foldr)(lambda pair, acc: func(*pair, acc), z, toList(bi))  #447 (line in Coconut source)


# Conversions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #442 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #453 (line in Coconut source)
_coconut_typevar_B_35 = _coconut.typing.TypeVar("_coconut_typevar_B_35", infer_variance=True)  #453 (line in Coconut source)

@_coconut_tco  #453 (line in Coconut source)
def fromList(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_35, _coconut_typevar_B_35])]) -> Bimap[_coconut_typevar_A_35, _coconut_typevar_B_35]:  #453 (line in Coconut source)
    """
    fromList :: (Ord a, Ord b) => [(a, b)] -> Bimap a b
    -- a pair replaces any earlier ones that share a key with it
    """  #457 (line in Coconut source)
    return _coconut_tail_call_of(_from_list)(lambda bi, pair: insert(*pair, bi), list(pairs))  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #453 (line in Coconut source)


@_coconut_tco  #461 (line in Coconut source)
def _from_list(step: _coconut.typing.Callable[[Bimap, (_coconut.typing.Tuple[T.Any, T.Any])], Bimap], pairs: T.List[(_coconut.typing.Tuple[T.Any, T.Any])]) -> Bimap:  #461 (line in Coconut source)
    """Inserts the pairs one by one, but only if some of them share a key, as that takes quadratic time."""  #462 (line in Coconut source)
    _coconut_where_lefts_0 = [x for x, _ in pairs]  #464 (line in Coconut source)
    _coconut_where_rights_0 = [y for _, y in pairs]  #465 (line in Coconut source)


    if len(set(_coconut_where_lefts_0)) == len(pairs) == len(set(_coconut_where_rights_0)):  #463 (line in Coconut source)
        return _coconut_tail_call_of(_from_unique)(pairs)  #463 (line in Coconut source)
    return reduce(step, pairs, empty)  #463 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_list)  #461 (line in Coconut source)


_coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #468 (line in Coconut source)
_coconut_typevar_B_36 = _coconut.typing.TypeVar("_coconut_typevar_B_36", infer_variance=True)  #468 (line in Coconut source)

@_coconut_tco  #468 (line in Coconut source)
def fromAList(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_36, _coconut_typevar_B_36])]) -> Bimap[_coconut_typevar_A_36, _coconut_typevar_B_36]:  #468 (line in Coconut source)
    """
    fromAList :: (Ord a, Ord b) => [(a, b)] -> Bimap a b
    -- fromList, but the earlier pairs stay
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(_from_list)(lambda bi, pair: tryInsert(*pair, bi), list(pairs))  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAList)  #468 (line in Coconut source)


_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #476 (line in Coconut source)
_coconut_typevar_B_37 = _coconut.typing.TypeVar("_coconut_typevar_B_37", infer_variance=True)  #476 (line in Coconut source)

@_coconut_tco  #476 (line in Coconut source)
def fromAscPairList(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_37, _coconut_typevar_B_37])]) -> Bimap[_coconut_typevar_A_37, _coconut_typevar_B_37]:  #476 (line in Coconut source)
    """
    fromAscPairList :: (Ord a, Ord b) => [(a, b)] -> Bimap a b
    -- raises an ErrorCall unless both sides are in strictly ascending order
    """  #480 (line in Coconut source)
    _coconut_where_items_1: T.List[T.Any] = list(pairs)  #484 (line in Coconut source)
    _coconut_where_ascending_0 = all((x1 < x2 and y1 < y2 for (x1, y1), (x2, y2) in zip(_coconut_where_items_1, _coconut_where_items_1[1:])))  #485 (line in Coconut source)


    if _coconut_where_ascending_0:  #481 (line in Coconut source)
        return _coconut_tail_call_of(fromAscPairListUnchecked)(_coconut_where_items_1)  #481 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #481 (line in Coconut source)
        "Data.Bimap.fromAscPairList: list not correctly ascending")  #482 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAscPairList)  #476 (line in Coconut source)


_coconut_typevar_A_38 = _coconut.typing.TypeVar("_coconut_typevar_A_38", infer_variance=True)  #488 (line in Coconut source)
_coconut_typevar_B_38 = _coconut.typing.TypeVar("_coconut_typevar_B_38", infer_variance=True)  #488 (line in Coconut source)

@_coconut_tco  #488 (line in Coconut source)
def fromAscPairListUnchecked(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[_coconut_typevar_A_38, _coconut_typevar_B_38])]) -> Bimap[_coconut_typevar_A_38, _coconut_typevar_B_38]:  #488 (line in Coconut source)
    """
    fromAscPairListUnchecked :: (Ord a, Ord b) => [(a, b)] -> Bimap a b
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(_from_unique)(pairs)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromAscPairListUnchecked)  #488 (line in Coconut source)


_coconut_typevar_A_39 = _coconut.typing.TypeVar("_coconut_typevar_A_39", infer_variance=True)  #495 (line in Coconut source)
_coconut_typevar_B_39 = _coconut.typing.TypeVar("_coconut_typevar_B_39", infer_variance=True)  #495 (line in Coconut source)

@_coconut_tco  #495 (line in Coconut source)
def toList(bi: Bimap[_coconut_typevar_A_39, _coconut_typevar_B_39]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_A_39, _coconut_typevar_B_39])]:  #495 (line in Coconut source)
    """
    toList :: Bimap a b -> [(a, b)]
    -- in order of the left keys
    """  #499 (line in Coconut source)
    return _coconut_tail_call_of(_Map.toList)(bi.left)  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #495 (line in Coconut source)


toAscList = toList  #503 (line in Coconut source)
assocs = toList  #504 (line in Coconut source)


_coconut_typevar_A_40 = _coconut.typing.TypeVar("_coconut_typevar_A_40", infer_variance=True)  #507 (line in Coconut source)
_coconut_typevar_B_40 = _coconut.typing.TypeVar("_coconut_typevar_B_40", infer_variance=True)  #507 (line in Coconut source)

@_coconut_tco  #507 (line in Coconut source)
def toAscListR(bi: Bimap[_coconut_typevar_A_40, _coconut_typevar_B_40]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_B_40, _coconut_typevar_A_40])]:  #507 (line in Coconut source)
    """
    toAscListR :: Bimap a b -> [(b, a)]
    -- in order of the right keys, with those first
    """  #511 (line in Coconut source)
    return _coconut_tail_call_of(_Map.toList)(bi.right)  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAscListR)  #507 (line in Coconut source)


_coconut_typevar_A_41 = _coconut.typing.TypeVar("_coconut_typevar_A_41", infer_variance=True)  #515 (line in Coconut source)

@_coconut_tco  #515 (line in Coconut source)
def keys(bi: Bimap[_coconut_typevar_A_41, T.Any]) -> T.List[_coconut_typevar_A_41]:  #515 (line in Coconut source)
    """
    keys :: Bimap a b -> [a]
    """  #518 (line in Coconut source)
    return _coconut_tail_call_of(_Map.keys)(bi.left)  #519 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #515 (line in Coconut source)


_coconut_typevar_B_41 = _coconut.typing.TypeVar("_coconut_typevar_B_41", infer_variance=True)  #522 (line in Coconut source)

@_coconut_tco  #522 (line in Coconut source)
def keysR(bi: Bimap[T.Any, _coconut_typevar_B_41]) -> T.List[_coconut_typevar_B_41]:  #522 (line in Coconut source)
    """
    keysR :: Bimap a b -> [b]
    """  #525 (line in Coconut source)
    return _coconut_tail_call_of(_Map.keys)(bi.right)  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keysR)  #522 (line in Coconut source)


elems = keysR  #529 (line in Coconut source)


_coconut_typevar_A_42 = _coconut.typing.TypeVar("_coconut_typevar_A_42", infer_variance=True)  #532 (line in Coconut source)
_coconut_typevar_B_42 = _coconut.typing.TypeVar("_coconut_typevar_B_42", infer_variance=True)  #532 (line in Coconut source)

def toMap(bi: Bimap[_coconut_typevar_A_42, _coconut_typevar_B_42]) -> T.Mapping[_coconut_typevar_A_42, _coconut_typevar_B_42]:  #532 (line in Coconut source)
    """
    toMap :: Bimap a b -> Map a b
    """  #535 (line in Coconut source)
    return bi.left  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMap)  #532 (line in Coconut source)


_coconut_typevar_A_43 = _coconut.typing.TypeVar("_coconut_typevar_A_43", infer_variance=True)  #539 (line in Coconut source)
_coconut_typevar_B_43 = _coconut.typing.TypeVar("_coconut_typevar_B_43", infer_variance=True)  #539 (line in Coconut source)

def toMapR(bi: Bimap[_coconut_typevar_A_43, _coconut_typevar_B_43]) -> T.Mapping[_coconut_typevar_B_43, _coconut_typevar_A_43]:  #539 (line in Coconut source)
    """
    toMapR :: Bimap a b -> Map b a
    """  #542 (line in Coconut source)
    return bi.right  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMapR)  #539 (line in Coconut source)


def valid(bi: Bimap[T.Any, T.Any]) -> bool:  #546 (line in Coconut source)
    """
    valid :: (Ord a, Ord b) => Bimap a b -> Bool
    -- whether the two sides agree, as they always do unless
    --  fromAscPairListUnchecked was given something else
    """  #551 (line in Coconut source)
    return _Map.valid(bi.left) and _Map.valid(bi.right) and bi.left == _coconut_frozendict({x: y for y, x in bi.right.items()})  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valid)  #546 (line in Coconut source)


__all__ = [  #555 (line in Coconut source)
    "Bimap",  #556 (line in Coconut source)
    "empty",  #557 (line in Coconut source)
    "twist",  #558 (line in Coconut source)
    "twisted",  #559 (line in Coconut source)
    "null",  #560 (line in Coconut source)
    "size",  #561 (line in Coconut source)
    "member",  #562 (line in Coconut source)
    "memberR",  #563 (line in Coconut source)
    "notMember",  #564 (line in Coconut source)
    "notMemberR",  #565 (line in Coconut source)
    "pairMember",  #566 (line in Coconut source)
    "pairNotMember",  #567 (line in Coconut source)
    "lookup",  #568 (line in Coconut source)
    "lookupR",  #569 (line in Coconut source)
    "singleton",  #570 (line in Coconut source)
    "insert",  #571 (line in Coconut source)
    "tryInsert",  #572 (line in Coconut source)
    "delete",  #573 (line in Coconut source)
    "deleteR",  #574 (line in Coconut source)
    "adjust",  #575 (line in Coconut source)
    "adjustR",  #576 (line in Coconut source)
    "adjustWithKey",  #577 (line in Coconut source)
    "adjustWithKeyR",  #578 (line in Coconut source)
    "update",  #579 (line in Coconut source)
    "updateR",  #580 (line in Coconut source)
    "updateWithKey",  #581 (line in Coconut source)
    "updateWithKeyR",  #582 (line in Coconut source)
    "findMin",  #583 (line in Coconut source)
    "findMinR",  #584 (line in Coconut source)
    "findMax",  #585 (line in Coconut source)
    "findMaxR",  #586 (line in Coconut source)
    "deleteFindMin",  #587 (line in Coconut source)
    "deleteFindMinR",  #588 (line in Coconut source)
    "deleteFindMax",  #589 (line in Coconut source)
    "deleteFindMaxR",  #590 (line in Coconut source)
    "deleteMin",  #591 (line in Coconut source)
    "deleteMinR",  #592 (line in Coconut source)
    "deleteMax",  #593 (line in Coconut source)
    "deleteMaxR",  #594 (line in Coconut source)
    "filter",  #595 (line in Coconut source)
    "partition",  #596 (line in Coconut source)
    "map",  #597 (line in Coconut source)
    "mapR",  #598 (line in Coconut source)
    "mapMonotonic",  #599 (line in Coconut source)
    "mapMonotonicR",  #600 (line in Coconut source)
    "fold",  #601 (line in Coconut source)
    "fromList",  #602 (line in Coconut source)
    "fromAList",  #603 (line in Coconut source)
    "fromAscPairList",  #604 (line in Coconut source)
    "fromAscPairListUnchecked",  #605 (line in Coconut source)
    "toList",  #606 (line in Coconut source)
    "toAscList",  #607 (line in Coconut source)
    "assocs",  #608 (line in Coconut source)
    "toAscListR",  #609 (line in Coconut source)
    "keys",  #610 (line in Coconut source)
    "keysR",  #611 (line in Coconut source)
    "elems",  #612 (line in Coconut source)
    "toMap",  #613 (line in Coconut source)
    "toMapR",  #614 (line in Coconut source)
    "valid", "_coconut_op_U21", "_coconut_op_U21_U3f", "_coconut_op_U21_U3e", "_coconut_op_U21_U3f_U3e"]  #615 (line in Coconut source)
