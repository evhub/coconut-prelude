#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbad6c063

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/TDigest/NonEmpty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.TDigest.NonEmpty (the tdigest package): digests of at least one number,
whose statistics are always there.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import prelude.Data.TDigest.Tree as _Tree  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #11 (line in Coconut source)
from prelude.Data.TDigest.Internal import Mean  #12 (line in Coconut source)
from prelude.Data.TDigest.Internal import Weight  #12 (line in Coconut source)
from prelude.Data.TDigest.Postprocess import HistBin  #13 (line in Coconut source)


class TDigest(_coconut.NamedTuple("TDigest", [("unEmpty", '_Tree.TDigest')])):  #16 (line in Coconut source)
    """
    newtype TDigest comp
    """  #19 (line in Coconut source)

    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('unEmpty',)  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        unEmpty: _Tree.TDigest  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unEmpty,) = _coconut.data_field_getters(1)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)

    def __mappend__(self, other: TDigest) -> TDigest:  #21 (line in Coconut source)
        return TDigest(self.unEmpty.__mappend__(other.unEmpty))  #22 (line in Coconut source)


    @_coconut_tco  #24 (line in Coconut source)
    def __histogram__(self) -> Maybe[_coconut.typing.Sequence[HistBin]]:  #24 (line in Coconut source)
        return _coconut_tail_call_of(self.unEmpty.__histogram__)()  #24 (line in Coconut source)


    @_coconut_tco  #26 (line in Coconut source)
    def __totalWeight__(self) -> Weight:  #26 (line in Coconut source)
        return _coconut_tail_call_of(totalWeight)(self)  #26 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unEmpty',))  #26 (line in Coconut source)

def _always(x: Maybe[float]) -> float:  #29 (line in Coconut source)
    return x.__toList__()[0]  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_always)  #29 (line in Coconut source)


def tdigest(compression: int, xs: NonEmpty[float]) -> TDigest:  #32 (line in Coconut source)
    """tdigest :: (Foldable1 f, KnownNat comp) => f Double -> TDigest comp"""  #33 (line in Coconut source)
    return TDigest(_Tree.tdigest(compression, T.cast(T.Any, xs)))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdigest)  #32 (line in Coconut source)


def singleton(compression: int, x: float) -> TDigest:  #37 (line in Coconut source)
    """singleton :: KnownNat comp => Double -> TDigest comp"""  #38 (line in Coconut source)
    return TDigest(_Tree.singleton(compression, x))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #37 (line in Coconut source)


def insert(x: float, td: TDigest) -> TDigest:  #42 (line in Coconut source)
    """insert :: KnownNat comp => Double -> TDigest comp -> TDigest comp"""  #43 (line in Coconut source)
    return TDigest(_Tree.insert(x, td.unEmpty))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #42 (line in Coconut source)


def insert_(x: float, td: TDigest) -> TDigest:  #47 (line in Coconut source)
    """insert' :: KnownNat comp => Double -> TDigest comp -> TDigest comp"""  #48 (line in Coconut source)
    return TDigest(_Tree.insert_(x, td.unEmpty))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert_)  #47 (line in Coconut source)


def compress(td: TDigest) -> TDigest:  #52 (line in Coconut source)
    """compress :: KnownNat comp => TDigest comp -> TDigest comp"""  #53 (line in Coconut source)
    return TDigest(_Tree.compress(td.unEmpty))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compress)  #52 (line in Coconut source)


def forceCompress(td: TDigest) -> TDigest:  #57 (line in Coconut source)
    """forceCompress :: KnownNat comp => TDigest comp -> TDigest comp"""  #58 (line in Coconut source)
    return TDigest(_Tree.forceCompress(td.unEmpty))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forceCompress)  #57 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def totalWeight(td: TDigest) -> Weight:  #62 (line in Coconut source)
    """totalWeight :: TDigest comp -> Weight"""  #63 (line in Coconut source)
    return _coconut_tail_call_of(_Tree.totalWeight)(td.unEmpty)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(totalWeight)  #62 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def minimumValue(td: TDigest) -> Mean:  #67 (line in Coconut source)
    """minimumValue :: TDigest comp -> Mean"""  #68 (line in Coconut source)
    return _coconut_tail_call_of(_Tree.minimumValue)(td.unEmpty)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumValue)  #67 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def maximumValue(td: TDigest) -> Mean:  #72 (line in Coconut source)
    """maximumValue :: TDigest comp -> Mean"""  #73 (line in Coconut source)
    return _coconut_tail_call_of(_Tree.maximumValue)(td.unEmpty)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumValue)  #72 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def median(td: TDigest) -> float:  #77 (line in Coconut source)
    """median :: TDigest comp -> Double"""  #78 (line in Coconut source)
    return _coconut_tail_call_of(_always)(_Tree.median(td))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(median)  #77 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def quantile(q: float, td: TDigest) -> float:  #82 (line in Coconut source)
    """quantile :: Double -> TDigest comp -> Double"""  #83 (line in Coconut source)
    return _coconut_tail_call_of(_always)(_Tree.quantile(q, td))  #84 (line in Coconut source)


#: icdf :: Double -> TDigest comp -> Double
if not TYPE_CHECKING: _coconut_lazy_annotate_def(quantile)  #82 (line in Coconut source)


icdf = quantile  #88 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def mean(td: TDigest) -> float:  #91 (line in Coconut source)
    """mean :: TDigest comp -> Double"""  #92 (line in Coconut source)
    return _coconut_tail_call_of(_always)(_Tree.mean(td))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mean)  #91 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def variance(td: TDigest) -> float:  #96 (line in Coconut source)
    """variance :: TDigest comp -> Double"""  #97 (line in Coconut source)
    return _coconut_tail_call_of(_always)(_Tree.variance(td))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(variance)  #96 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def stddev(td: TDigest) -> float:  #101 (line in Coconut source)
    """stddev :: TDigest comp -> Double"""  #102 (line in Coconut source)
    return _coconut_tail_call_of(_always)(_Tree.stddev(td))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stddev)  #101 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def cdf(x: float, td: TDigest) -> float:  #106 (line in Coconut source)
    """cdf :: Double -> TDigest comp -> Double"""  #107 (line in Coconut source)
    return _coconut_tail_call_of(_Tree.cdf)(x, td)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cdf)  #106 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def size(td: TDigest) -> int:  #111 (line in Coconut source)
    """size :: TDigest comp -> Int"""  #112 (line in Coconut source)
    return _coconut_tail_call_of(_Tree.size)(td.unEmpty)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #111 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def valid(td: TDigest) -> bool:  #116 (line in Coconut source)
    """valid :: TDigest comp -> Bool"""  #117 (line in Coconut source)
    return _coconut_tail_call_of(_Tree.valid)(td.unEmpty)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valid)  #116 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def validate(td: TDigest) -> Either[str, TDigest]:  #121 (line in Coconut source)
    """validate :: TDigest comp -> Either String (TDigest comp)"""  #122 (line in Coconut source)
    return _coconut_tail_call_of(_Tree.validate(td.unEmpty).__fmap__)(TDigest)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validate)  #121 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def debugPrint(td: TDigest) -> IO[Unit]:  #126 (line in Coconut source)
    """debugPrint :: TDigest comp -> IO ()"""  #127 (line in Coconut source)
    return _coconut_tail_call_of(_Tree.debugPrint)(td.unEmpty)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(debugPrint)  #126 (line in Coconut source)


__all__ = [  #131 (line in Coconut source)
    "TDigest",  #132 (line in Coconut source)
    "tdigest",  #133 (line in Coconut source)
    "singleton",  #134 (line in Coconut source)
    "insert",  #135 (line in Coconut source)
    "insert_",  #136 (line in Coconut source)
    "compress",  #137 (line in Coconut source)
    "forceCompress",  #138 (line in Coconut source)
    "totalWeight",  #139 (line in Coconut source)
    "minimumValue",  #140 (line in Coconut source)
    "maximumValue",  #141 (line in Coconut source)
    "median",  #142 (line in Coconut source)
    "quantile",  #143 (line in Coconut source)
    "mean",  #144 (line in Coconut source)
    "variance",  #145 (line in Coconut source)
    "stddev",  #146 (line in Coconut source)
    "cdf",  #147 (line in Coconut source)
    "icdf",  #148 (line in Coconut source)
    "size",  #149 (line in Coconut source)
    "valid",  #150 (line in Coconut source)
    "validate",  #151 (line in Coconut source)
    "debugPrint"]  #152 (line in Coconut source)
