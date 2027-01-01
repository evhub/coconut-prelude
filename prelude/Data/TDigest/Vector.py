#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x216de68b

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/TDigest/Vector.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.TDigest.Vector (the tdigest package): digests that are a list of
centroids, in order, which new numbers are merged into, many at a time.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import math as _math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.foldable import toList  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.Data.TDigest.Internal import Centroid  #11 (line in Coconut source)
from prelude.Data.TDigest.Internal import Mean  #11 (line in Coconut source)
from prelude.Data.TDigest.Internal import Weight  #11 (line in Coconut source)
from prelude.Data.TDigest.Internal import _combined  #11 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import HistBin  #12 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import cdf  #12 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import histogram  #12 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import histogramFromCentroids  #12 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import icdf  #12 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import mean  #12 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import median  #12 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import quantile  #12 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import stddev  #12 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import variance  #12 (line in Coconut source)


#: how many centroids to have for each unit of compression
sizeCoefficient = 32  #27 (line in Coconut source)


class TDigest(_coconut.NamedTuple("TDigest", [("compression", 'int'), ("centroids", '_coconut.typing.Sequence[Centroid]'), ("buffer", 'T.Any'), ("buffered", 'int'), ("fromTheLeft", 'bool')])):  #30 (line in Coconut source)
    """
    data TDigest (compression :: Nat)
    -- a digest of numbers, some of which aren't among its centroids yet: they're in the
    --  buffer, which is a linked list. It's merged from either end in turn, since that
    --  has an effect on what is put together
    """  #42 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('compression', 'centroids', 'buffer', 'buffered', 'fromTheLeft')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        compression: int  #30 (line in Coconut source)
        centroids: _coconut.typing.Sequence[Centroid]  #30 (line in Coconut source)
        buffer: T.Any  #30 (line in Coconut source)
        buffered: int  #30 (line in Coconut source)
        fromTheLeft: bool  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (compression, centroids, buffer, buffered, fromTheLeft,) = _coconut.data_field_getters(5)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    def __new__(cls,  #30 (line in Coconut source)
        compression: int,  #31 (line in Coconut source)
        centroids: _coconut.typing.Sequence[Centroid]=(),  #32 (line in Coconut source)
        buffer: T.Any=(),  #33 (line in Coconut source)
        buffered: int=0,  #34 (line in Coconut source)
        fromTheLeft: bool=True):  #35 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (compression, centroids, buffer, buffered, fromTheLeft))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2], 4: __new__.__defaults__[3]}  #30 (line in Coconut source)
        _field_defaults = {"centroids": __new__.__defaults__[0], "buffer": __new__.__defaults__[1], "buffered": __new__.__defaults__[2], "fromTheLeft": __new__.__defaults__[3]}  #30 (line in Coconut source)

    def __mempty__(self) -> TDigest:  #43 (line in Coconut source)
        return TDigest(self.compression)  #43 (line in Coconut source)


    def __mappend__(self, other: TDigest) -> TDigest:  #45 (line in Coconut source)
        return TDigest(  #45 (line in Coconut source)
            self.compression,  #46 (line in Coconut source)
            _merged(  #47 (line in Coconut source)
                self.compression * sizeCoefficient,  #48 (line in Coconut source)
                True,  #49 (line in Coconut source)
                [*self.centroids, *other.centroids, *_waiting(self), *_waiting(other)]),  #50 (line in Coconut source)
            fromTheLeft=self.fromTheLeft != other.fromTheLeft)  #52 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __histogram__(self) -> Maybe[_coconut.typing.Sequence[HistBin]]:  #55 (line in Coconut source)
        return _coconut_tail_call_of(histogram)(histogramFromCentroids(getCentroids(self)))  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __totalWeight__(self) -> Weight:  #58 (line in Coconut source)
        return _coconut_tail_call_of(totalWeight)(self)  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('compression', 'centroids', 'buffer', 'buffered', 'fromTheLeft'))  #58 (line in Coconut source)

def _waiting(td: TDigest) -> T.List[Centroid]:  #61 (line in Coconut source)
    """The numbers in the buffer, the last one first."""  #62 (line in Coconut source)
    return (  #63 (line in Coconut source)
        [(x, 1.0) for x in  #65 (line in Coconut source)
        unfold(lambda cell: cell or None, td.buffer)])  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_waiting)  #61 (line in Coconut source)


def _merged(comp: float, from_the_left: bool, centroids: _coconut.typing.Sequence[Centroid]) -> _coconut.typing.Sequence[Centroid]:  #70 (line in Coconut source)
    """All of them, in order, where those that are close together are one."""  #71 (line in Coconut source)
    if not centroids:  #72 (line in Coconut source)
        return ()  #73 (line in Coconut source)
    first, *others = sorted(centroids, key=_coconut.operator.itemgetter((0)), reverse=not from_the_left)  #74 (line in Coconut source)
    total = _math.fsum((w for _, w in centroids))  #75 (line in Coconut source)

    def limit(q: float) -> float:  #77 (line in Coconut source)
        """Where a centroid that starts at q has to end."""  #78 (line in Coconut source)
        k = _index(comp, q) + 1  #79 (line in Coconut source)
        return 1.0 if k > comp else 0.5 * (_math.sin((k / comp - 0.5) * _math.pi) + 1)  #80 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(limit, None, lambda: {"float": lambda: float})  #77 (line in Coconut source)


    def step(state: T.Any, centroid: Centroid) -> T.Any:  #82 (line in Coconut source)
        """What's done, if that's the end of it, and the one that's being put together."""  #83 (line in Coconut source)
        _, start, end, sofar = state  #84 (line in Coconut source)
        after = start + sofar[1] / total  #85 (line in Coconut source)
        return (  #86 (line in Coconut source)
            (None, start, end, _combined(sofar, centroid))) if after + centroid[1] / total <= end else (  #87 (line in Coconut source)
            sofar, after, limit(after), centroid)  #88 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"T": lambda: T, "Centroid": lambda: Centroid})  #82 (line in Coconut source)


    states = (list)(scan(step, others, (None, 0.0, limit(0.0), first)))  #90 (line in Coconut source)
    done = [  #91 (line in Coconut source)
        *(sofar for sofar, _, _, _ in states if sofar is not None),  #92 (line in Coconut source)
        states[-1][3]]  #93 (line in Coconut source)
    return tuple(done if from_the_left else reversed(done))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_merged)  #70 (line in Coconut source)


def _index(comp: float, q: float) -> float:  #98 (line in Coconut source)
    """
    Which centroid a quantile is in, if there are comp of them, that are smaller near the
    ends.
    """  #102 (line in Coconut source)
    return comp * (_math.asin(2 * min(max(q, 0.0), 1.0) - 1) / _math.pi + 0.5)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_index)  #98 (line in Coconut source)


def emptyTDigest(compression: int) -> TDigest:  #106 (line in Coconut source)
    """emptyTDigest :: TDigest comp"""  #107 (line in Coconut source)
    return TDigest(compression)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptyTDigest)  #106 (line in Coconut source)


def tdigest(compression: int, xs: _coconut.typing.Iterable[float]) -> TDigest:  #111 (line in Coconut source)
    """
    tdigest :: (Foldable f, KnownNat comp) => f Double -> TDigest comp
    """  #114 (line in Coconut source)
    return reduce(lambda td, x: insert(x, td), toList(xs), TDigest(compression))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigest)  #111 (line in Coconut source)


def singleton(compression: int, x: float) -> TDigest:  #118 (line in Coconut source)
    """singleton :: Double -> TDigest comp"""  #119 (line in Coconut source)
    return TDigest(compression, ((float(x), 1.0),))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #118 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def insert(x: float, td: TDigest) -> TDigest:  #123 (line in Coconut source)
    """insert :: KnownNat comp => Double -> TDigest comp -> TDigest comp"""  #124 (line in Coconut source)
    return _coconut_tail_call_of(compress)(insert_(x, td))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #123 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def insert_(x: float, td: TDigest) -> TDigest:  #128 (line in Coconut source)
    """
    insert' :: KnownNat comp => Double -> TDigest comp -> TDigest comp
    -- which only puts it into the buffer
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of(td._replace)(buffer=(float(x), td.buffer), buffered=td.buffered + 1)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert_)  #128 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def compress(td: TDigest) -> TDigest:  #136 (line in Coconut source)
    """
    compress :: KnownNat comp => TDigest comp -> TDigest comp
    -- if there's a lot in the buffer
    """  #140 (line in Coconut source)
    if td.buffered > 2 * td.compression * sizeCoefficient:  #141 (line in Coconut source)
        return _coconut_tail_call_of(forceCompress)(td)  #141 (line in Coconut source)
    return td  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compress)  #136 (line in Coconut source)


def forceCompress(td: TDigest) -> TDigest:  #144 (line in Coconut source)
    """forceCompress :: KnownNat comp => TDigest comp -> TDigest comp"""  #145 (line in Coconut source)
    return TDigest(  #146 (line in Coconut source)
        td.compression,  #147 (line in Coconut source)
        _merged(  #148 (line in Coconut source)
            td.compression * sizeCoefficient,  #149 (line in Coconut source)
            td.fromTheLeft,  #150 (line in Coconut source)
            [*td.centroids, *_waiting(td)]),  #151 (line in Coconut source)
        fromTheLeft=not td.fromTheLeft)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceCompress)  #144 (line in Coconut source)


def getCentroids(td: TDigest) -> _coconut.typing.Sequence[Centroid]:  #157 (line in Coconut source)
    """
    getCentroids :: TDigest comp -> [Centroid]
    -- in order, with those that were in the buffer
    """  #161 (line in Coconut source)
    return (forceCompress(td) if td.buffered else td).centroids  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getCentroids)  #157 (line in Coconut source)


def totalWeight(td: TDigest) -> Weight:  #165 (line in Coconut source)
    """totalWeight :: TDigest comp -> Weight"""  #166 (line in Coconut source)
    return _math.fsum((w for _, w in td.centroids)) + td.buffered  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(totalWeight)  #165 (line in Coconut source)


def size(td: TDigest) -> int:  #170 (line in Coconut source)
    """
    size :: TDigest comp -> Int
    -- how many centroids there are, and numbers in the buffer
    """  #174 (line in Coconut source)
    return len(td.centroids) + td.buffered  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #170 (line in Coconut source)


def minimumValue(td: TDigest) -> Mean:  #178 (line in Coconut source)
    """minimumValue :: KnownNat comp => TDigest comp -> Mean"""  #179 (line in Coconut source)
    return next((x for x, _ in getCentroids(td)), _math.inf)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumValue)  #178 (line in Coconut source)


def maximumValue(td: TDigest) -> Mean:  #183 (line in Coconut source)
    """maximumValue :: KnownNat comp => TDigest comp -> Mean"""  #184 (line in Coconut source)
    return next((x for x, _ in reversed(getCentroids(td))), -_math.inf)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumValue)  #183 (line in Coconut source)


def valid(td: TDigest) -> bool:  #188 (line in Coconut source)
    """valid :: TDigest comp -> Bool"""  #189 (line in Coconut source)
    return (isinstance)(validate(td), Right)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valid)  #188 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def validate(td: TDigest) -> Either[str, TDigest]:  #193 (line in Coconut source)
    """validate :: TDigest comp -> Either String (TDigest comp)"""  #194 (line in Coconut source)
    if td.buffered != len(_waiting(td)):  #197 (line in Coconut source)
        return _coconut_tail_call_of(Left)(f"Buffer length doesn't match: {(td.buffered, len(_waiting(td)))}")  #196 (line in Coconut source)
    if any((a[0] > b[0] for a, b in windowsof(2, td.centroids))):  #199 (line in Coconut source)
        return _coconut_tail_call_of(Left)("Data buffer isn't ordered")  #198 (line in Coconut source)
    return _coconut_tail_call_of(Right)(td)  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validate)  #193 (line in Coconut source)


__all__ = [  #204 (line in Coconut source)
    "TDigest",  #205 (line in Coconut source)
    "emptyTDigest",  #206 (line in Coconut source)
    "sizeCoefficient",  #207 (line in Coconut source)
    "tdigest",  #208 (line in Coconut source)
    "singleton",  #209 (line in Coconut source)
    "insert",  #210 (line in Coconut source)
    "insert_",  #211 (line in Coconut source)
    "compress",  #212 (line in Coconut source)
    "forceCompress",  #213 (line in Coconut source)
    "getCentroids",  #214 (line in Coconut source)
    "totalWeight",  #215 (line in Coconut source)
    "minimumValue",  #216 (line in Coconut source)
    "maximumValue",  #217 (line in Coconut source)
    "median",  #218 (line in Coconut source)
    "quantile",  #219 (line in Coconut source)
    "mean",  #220 (line in Coconut source)
    "variance",  #221 (line in Coconut source)
    "stddev",  #222 (line in Coconut source)
    "cdf",  #223 (line in Coconut source)
    "icdf",  #224 (line in Coconut source)
    "size",  #225 (line in Coconut source)
    "valid",  #226 (line in Coconut source)
    "validate"]  #227 (line in Coconut source)
