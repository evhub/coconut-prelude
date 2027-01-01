#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe4855962

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Ersatz/Relation/Data.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Ersatz.Relation.Data: relations between the values of two ranges, as an array of
Bits. Their bounds are those of an array whose indices are pairs:
((1, 1), (3, 4)) is for relations from 1, 2, and 3 to 1, 2, 3, and 4.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.foldable import traverse  #11 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.Control.Monad.State import State  #13 (line in Coconut source)
from prelude.Data.Array import Array  #14 (line in Coconut source)
from prelude.Data.Array import array  #14 (line in Coconut source)
from prelude.Data.Array import assocs as array_assocs  #14 (line in Coconut source)
from prelude.Data.Array import elems as array_elems  #14 (line in Coconut source)
from prelude.Data.Array import index  #14 (line in Coconut source)
from prelude.Data.Array import indices as array_indices  #14 (line in Coconut source)
from prelude.Data.Ix import range_  #22 (line in Coconut source)
from prelude.Ersatz.Bit import Bit  #23 (line in Coconut source)
from prelude.Ersatz.Bit import bool_  #23 (line in Coconut source)
from prelude.Ersatz.Bits import Bits  #24 (line in Coconut source)
from prelude.Ersatz.Bits import sumBit  #24 (line in Coconut source)
from prelude.Ersatz.Codec import decode  #25 (line in Coconut source)
from prelude.Ersatz.Solution import Solution  #26 (line in Coconut source)
from prelude.Ersatz.Variable import exists  #27 (line in Coconut source)


#: the least and the greatest pair
if TYPE_CHECKING:  #31 (line in Coconut source)
    Bounds = _coconut.TypeAliasType("Bounds", '(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), (_coconut.typing.Tuple[T.Any, T.Any])])')  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    Bounds = _coconut_type_alias('Bounds', '(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), (_coconut.typing.Tuple[T.Any, T.Any])])', _coconut.globals())  #31 (line in Coconut source)



class Relation(_coconut.NamedTuple("Relation", [("getArray", 'Array[Bit]')])):  #34 (line in Coconut source)
    """
    newtype Relation a b = Relation (Array (a, b) Bit)
    """  #37 (line in Coconut source)

    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('getArray',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        getArray: Array[Bit]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getArray,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    @_coconut_tco  #39 (line in Coconut source)
    def __decode__(self, solution: Solution) -> Maybe[Array[bool]]:  #39 (line in Coconut source)
        return _coconut_tail_call_of(decode)(solution, self.getArray)  #40 (line in Coconut source)


    def __equatable__(self, other: Relation) -> Bit:  #42 (line in Coconut source)
        from prelude.Ersatz.Relation.Prop import implies  #43 (line in Coconut source)
        return implies(self, other) & implies(other, self)  #44 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getArray',))  #44 (line in Coconut source)

@do  #47 (line in Coconut source)
@_coconut_lazy_annotated  #48 (line in Coconut source)
async def relation(bnds: Bounds) -> State[T.Any, Relation]:  #48 (line in Coconut source)
    """
    relation :: (Ix a, Ix b, MonadSAT s m) => ((a, b), (a, b)) -> m (Relation a b)
    -- one that the solver finds
    """  #52 (line in Coconut source)
    pairs = range_(bnds)  #53 (line in Coconut source)
    bits = await _several(pairs, lambda _: exists(Bit))  #54 (line in Coconut source)
    return pure(build(bnds, zip(pairs, bits)))  #55 (line in Coconut source)



@do  #58 (line in Coconut source)
@_coconut_lazy_annotated  #59 (line in Coconut source)
async def symmetric_relation(bnds: Bounds) -> State[T.Any, Relation]:  #59 (line in Coconut source)
    """
    symmetric_relation :: (MonadSAT s m, Ix b) => ((b, b), (b, b)) -> m (Relation b b)
    -- a symmetric one, with half as many variables
    """  #63 (line in Coconut source)
    pairs = [(x, y) for x, y in range_(bnds) if x <= y]  #64 (line in Coconut source)
    bits = await _several(pairs, lambda _: exists(Bit))  #65 (line in Coconut source)
    half = dict(zip(pairs, bits))  #66 (line in Coconut source)
    return pure(  #67 (line in Coconut source)
        buildFrom(bnds, lambda pair: half[pair] if pair in half else half[pair[::-1]]))  #68 (line in Coconut source)



@_coconut_tco  #72 (line in Coconut source)
def _several(xs: T.List[T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> State[T.Any, T.List[Bit]]:  #72 (line in Coconut source)
    if xs:  #73 (line in Coconut source)
        return _coconut_tail_call_of(traverse)(func, xs)  #73 (line in Coconut source)
    return _coconut_tail_call_of(State.__pure__)([])  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_several)  #72 (line in Coconut source)


def build(bnds: Bounds, pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), Bit])]) -> Relation:  #76 (line in Coconut source)
    """
    build :: (Ix a, Ix b) => ((a, b), (a, b)) -> [((a, b), Bit)] -> Relation a b
    """  #79 (line in Coconut source)
    return Relation(array(bnds, pairs))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(build)  #76 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def buildFrom(bnds: Bounds, func: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Any, T.Any])], Bit]) -> Relation:  #83 (line in Coconut source)
    """
    buildFrom :: (Ix a, Ix b) => ((a, b), (a, b)) -> ((a, b) -> Bit) -> Relation a b
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(build)(bnds, [(pair, func(pair)) for pair in range_(bnds)])  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildFrom)  #83 (line in Coconut source)


@do  #90 (line in Coconut source)
@_coconut_lazy_annotated  #91 (line in Coconut source)
async def buildFromM(  #91 (line in Coconut source)
    bnds: Bounds,  #92 (line in Coconut source)
    func: _coconut.typing.Callable[[(_coconut.typing.Tuple[T.Any, T.Any])], State[T.Any, Bit]]  #93 (line in Coconut source)
    ) -> State[T.Any, Relation]:  #94 (line in Coconut source)
    """
    buildFromM :: (Ix a, Ix b, MonadSAT s m) => ((a, b), (a, b)) -> ((a, b) -> m Bit) -> m (Relation a b)
    """  #97 (line in Coconut source)
    pairs = range_(bnds)  #98 (line in Coconut source)
    bits = await _several(pairs, func)  #99 (line in Coconut source)
    return pure(build(bnds, zip(pairs, bits)))  #100 (line in Coconut source)



@_coconut_tco  #103 (line in Coconut source)
def identity(bnds: Bounds) -> Relation:  #103 (line in Coconut source)
    """
    identity :: Ix a => ((a, a), (a, a)) -> Relation a a
    """  #106 (line in Coconut source)
    if _is_square(bnds):  #109 (line in Coconut source)
        return _coconut_tail_call_of(buildFrom)(bnds, lambda pair: bool_(pair[0] == pair[1]))  #108 (line in Coconut source)
    return _coconut_tail_call_of(error)("The domain must equal the codomain!")  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(identity)  #103 (line in Coconut source)


def _is_square(bnds: Bounds) -> bool:  #114 (line in Coconut source)
    return (bnds[0][0] == bnds[0][1] and bnds[1][0] == bnds[1][1])  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_square)  #114 (line in Coconut source)


def bounds(r: Relation) -> Bounds:  #119 (line in Coconut source)
    """
    bounds :: (Ix a, Ix b) => Relation a b -> ((a, b), (a, b))
    """  #122 (line in Coconut source)
    return r.getArray.arrBounds  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bounds)  #119 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def at(r: Relation, pair: (_coconut.typing.Tuple[T.Any, T.Any])) -> Bit:  #126 (line in Coconut source)
    """
    (!) :: (Ix a, Ix b) => Relation a b -> (a, b) -> Bit
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(index)(r.getArray, pair)  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #126 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def indices(r: Relation) -> T.List[(_coconut.typing.Tuple[T.Any, T.Any])]:  #133 (line in Coconut source)
    """
    indices :: (Ix a, Ix b) => Relation a b -> [(a, b)]
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(array_indices)(r.getArray)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indices)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def assocs(r: Relation) -> T.List[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, T.Any]), Bit])]:  #140 (line in Coconut source)
    """
    assocs :: (Ix a, Ix b) => Relation a b -> [((a, b), Bit)]
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(array_assocs)(r.getArray)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assocs)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def elems(r: Relation) -> T.List[Bit]:  #147 (line in Coconut source)
    """
    elems :: (Ix a, Ix b) => Relation a b -> [Bit]
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(array_elems)(r.getArray)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elems)  #147 (line in Coconut source)


@_coconut_tco  #154 (line in Coconut source)
def domain(r: Relation) -> T.List[T.Any]:  #154 (line in Coconut source)
    """
    domain :: (Ix a, Ix b) => Relation a b -> [a]
    """  #157 (line in Coconut source)
    _coconut_where_least_0, _coconut_where_greatest_0 = bounds(r)  #159 (line in Coconut source)


    return _coconut_tail_call_of(range_)((_coconut_where_least_0[0], _coconut_where_greatest_0[0]))  #158 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(domain)  #154 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def codomain(r: Relation) -> T.List[T.Any]:  #162 (line in Coconut source)
    """
    codomain :: (Ix a, Ix b) => Relation a b -> [b]
    """  #165 (line in Coconut source)
    _coconut_where_least_1, _coconut_where_greatest_1 = bounds(r)  #167 (line in Coconut source)


    return _coconut_tail_call_of(range_)((_coconut_where_least_1[1], _coconut_where_greatest_1[1]))  #166 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(codomain)  #162 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def universe(r: Relation) -> T.List[T.Any]:  #170 (line in Coconut source)
    """
    universe :: Ix a => Relation a a -> [a]
    """  #173 (line in Coconut source)
    if is_homogeneous(r):  #174 (line in Coconut source)
        return _coconut_tail_call_of(domain)(r)  #174 (line in Coconut source)
    return _coconut_tail_call_of(error)("Relation is not homogeneous!")  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universe)  #170 (line in Coconut source)


def universeSize(r: Relation) -> int:  #177 (line in Coconut source)
    """
    universeSize :: Ix a => Relation a a -> Int
    """  #180 (line in Coconut source)
    return (  #181 (line in Coconut source)
        (len)(  #184 (line in Coconut source)
        (universe)(r)))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(universeSize)  #177 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def is_homogeneous(r: Relation) -> bool:  #188 (line in Coconut source)
    """
    is_homogeneous :: Ix a => Relation a a -> Bool
    -- whether it's between the values of one range
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of((_is_square))(  #193 (line in Coconut source)
        (bounds)(r))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_homogeneous)  #188 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def card(r: Relation) -> Bits:  #200 (line in Coconut source)
    """
    card :: (Ix a, Ix b) => Relation a b -> Bits
    -- how many pairs it has
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of((sumBit))(  #205 (line in Coconut source)
        (elems)(r))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(card)  #200 (line in Coconut source)


def table(arr: Array[bool]) -> str:  #212 (line in Coconut source)
    """
    table :: (Ix a, Ix b) => Array (a, b) Bool -> String
    -- a decoded relation, with a line for each value on its left, and a * for each pair
    """  #216 (line in Coconut source)
    _coconut_where_left_0, _coconut_where_right_0 = arr.arrBounds  #223 (line in Coconut source)


    return "".join(  #217 (line in Coconut source)
        [" ".join(  #218 (line in Coconut source)
            ["*" if index(arr, (x, y)) else "." for y in range_((_coconut_where_left_0[1], _coconut_where_right_0[1]))]  #219 (line in Coconut source)
        ) + "\n"  #220 (line in Coconut source)
        for x in range_((_coconut_where_left_0[0], _coconut_where_right_0[0]))])  #221 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(table)  #212 (line in Coconut source)


__all__ = [  #226 (line in Coconut source)
    "Bounds",  #227 (line in Coconut source)
    "Relation",  #228 (line in Coconut source)
    "relation",  #229 (line in Coconut source)
    "symmetric_relation",  #230 (line in Coconut source)
    "build",  #231 (line in Coconut source)
    "buildFrom",  #232 (line in Coconut source)
    "buildFromM",  #233 (line in Coconut source)
    "identity",  #234 (line in Coconut source)
    "bounds",  #235 (line in Coconut source)
    "at",  #236 (line in Coconut source)
    "indices",  #237 (line in Coconut source)
    "assocs",  #238 (line in Coconut source)
    "elems",  #239 (line in Coconut source)
    "domain",  #240 (line in Coconut source)
    "codomain",  #241 (line in Coconut source)
    "universe",  #242 (line in Coconut source)
    "universeSize",  #243 (line in Coconut source)
    "is_homogeneous",  #244 (line in Coconut source)
    "card",  #245 (line in Coconut source)
    "table"]  #246 (line in Coconut source)
