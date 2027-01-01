#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xddff219a

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/FuzzySet/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.FuzzySet.Internal: the sets, how texts are split into grams, and the scores.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from collections import Counter as _Counter  #6 (line in Coconut source)
from math import sqrt  #7 (line in Coconut source)

from prelude.Data.Char import isAlphaNum  #9 (line in Coconut source)
from prelude.Data.Char import isSpace  #9 (line in Coconut source)
from prelude.Data.Char import toLower  #9 (line in Coconut source)
from prelude.Data.Text.Metrics import levenshteinNorm  #10 (line in Coconut source)


class FuzzySetItem(_coconut.NamedTuple("FuzzySetItem", [("vectorMagnitude", 'float'), ("normalizedEntry", 'str')])):  #13 (line in Coconut source)
    """
    data FuzzySetItem = FuzzySetItem {vectorMagnitude :: Double, normalizedEntry :: Text}
    """  #16 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('vectorMagnitude', 'normalizedEntry')  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        vectorMagnitude: float  #13 (line in Coconut source)
        normalizedEntry: str  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (vectorMagnitude, normalizedEntry,) = _coconut.data_field_getters(2)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)
    __record_syntax__ = True  #17 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('vectorMagnitude', 'normalizedEntry'))  #17 (line in Coconut source)

class GramInfo(_coconut.NamedTuple("GramInfo", [("itemIndex", 'int'), ("gramCount", 'int')])):  #20 (line in Coconut source)
    """
    data GramInfo = GramInfo {itemIndex :: Int, gramCount :: Int}
    -- how many times a gram is in one of the items
    """  #24 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('itemIndex', 'gramCount')  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        itemIndex: int  #20 (line in Coconut source)
        gramCount: int  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (itemIndex, gramCount,) = _coconut.data_field_getters(2)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    __record_syntax__ = True  #25 (line in Coconut source)


    #: type FuzzyMatch = (Double, Text) -- a score from 0 to 1, and an entry
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('itemIndex', 'gramCount'))  #25 (line in Coconut source)

if TYPE_CHECKING:  #29 (line in Coconut source)
    FuzzyMatch = _coconut.TypeAliasType("FuzzyMatch", '(_coconut.typing.Tuple[float, str])')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    FuzzyMatch = _coconut_type_alias('FuzzyMatch', '(_coconut.typing.Tuple[float, str])', _coconut.globals())  #29 (line in Coconut source)



class FuzzySet(_coconut.NamedTuple("FuzzySet", [("exactSet", 'T.Mapping[str, str]'), ("matchDict", 'T.Mapping[str, T.Tuple[GramInfo, ...]]'), ("items", 'T.Mapping[int, T.Tuple[FuzzySetItem, ...]]'), ("gramSizeLower", 'int'), ("gramSizeUpper", 'int'), ("useLevenshtein", 'bool')])):  #32 (line in Coconut source)
    """
    data FuzzySet = FuzzySet
      { exactSet :: HashMap Text Text
      , matchDict :: HashMap Text [GramInfo]
      , items :: HashMap Int (Vector FuzzySetItem)
      , gramSizeLower :: Int
      , gramSizeUpper :: Int
      , useLevenshtein :: Bool
      }
    -- exactSet has the entries by themselves in lowercase, matchDict which items each
    --  gram is in, and items, for each size of grams, the entries in the order they were
    --  added
    """  #52 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('exactSet', 'matchDict', 'items', 'gramSizeLower', 'gramSizeUpper', 'useLevenshtein')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        exactSet: T.Mapping[str, str]  #32 (line in Coconut source)
        matchDict: T.Mapping[str, T.Tuple[GramInfo, ...]]  #32 (line in Coconut source)
        items: T.Mapping[int, T.Tuple[FuzzySetItem, ...]]  #32 (line in Coconut source)
        gramSizeLower: int  #32 (line in Coconut source)
        gramSizeUpper: int  #32 (line in Coconut source)
        useLevenshtein: bool  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exactSet, matchDict, items, gramSizeLower, gramSizeUpper, useLevenshtein,) = _coconut.data_field_getters(6)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    __record_syntax__ = True  #53 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exactSet', 'matchDict', 'items', 'gramSizeLower', 'gramSizeUpper', 'useLevenshtein'))  #53 (line in Coconut source)

def normalized(text: str) -> str:  #56 (line in Coconut source)
    """
    normalized :: Text -> Text
    -- in lowercase, with only letters, digits, spaces, and commas
    """  #60 (line in Coconut source)
    return (  #61 (line in Coconut source)
        "".join(  #65 (line in Coconut source)
        [c for _coconut_obj in  #64 (line in Coconut source)
        text for  #62 (line in Coconut source)
        c in  #64 (line in Coconut source)
        [toLower(_coconut_obj)] if  #63 (line in Coconut source)
        isAlphaNum(c) or isSpace(c) or c == ","]))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalized)  #56 (line in Coconut source)


def grams(text: str, size: int) -> T.List[str]:  #69 (line in Coconut source)
    """
    grams :: Text -> Int -> [Text]
    -- each part of a text of that length, with a dash at both ends:
    --  grams("cat", 2) == ["-c", "ca", "at", "t-"]
    """  #74 (line in Coconut source)
    if size < 2:  #75 (line in Coconut source)
        raise ValueError("gram size must be at least 2")  #76 (line in Coconut source)
    return (  #77 (line in Coconut source)
        (list)(  #80 (line in Coconut source)
        (map)("".join,  #79 (line in Coconut source)
        windowsof(size, f"-{normalized(text)}-"))))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grams)  #69 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def gramVector(text: str, size: int) -> T.Mapping[str, int]:  #84 (line in Coconut source)
    """
    gramVector :: Text -> Int -> HashMap Text Int
    -- how many times each gram is in a text
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(_Counter(grams(text, size)))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gramVector)  #84 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def norm(counts: _coconut.typing.Iterable[int]) -> float:  #92 (line in Coconut source)
    """
    norm :: [Int] -> Double
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of((sqrt))(  #96 (line in Coconut source)
        (sum)(  #99 (line in Coconut source)
        _coconut_obj ** 2 for _coconut_obj in counts))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(norm)  #92 (line in Coconut source)


def distance(a: str, b: str) -> float:  #104 (line in Coconut source)
    """
    distance :: Text -> Text -> Double
    -- how alike two texts are, from 0 to 1, by their edit distance
    """  #108 (line in Coconut source)
    return float(levenshteinNorm(a, b))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(distance)  #104 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def matches(fuzzy: FuzzySet, vector: T.Mapping[str, int]) -> T.Mapping[int, int]:  #112 (line in Coconut source)
    """
    matches :: FuzzySet -> HashMap Text Int -> HashMap Int Int
    -- for each item that shares grams with the vector, the dot product of their counts
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of((frozendict))((mapreduce)(ident, (  #117 (line in Coconut source)
        (info.itemIndex, n * info.gramCount)  #118 (line in Coconut source)
        for gram, n in vector.items()  #119 (line in Coconut source)
        for info in fuzzy.matchDict.get(gram, ()))  #120 (line in Coconut source)
        , reduce_func=(_coconut.operator.add)))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matches)  #112 (line in Coconut source)


def getMatches(  #124 (line in Coconut source)
    fuzzy: FuzzySet,  #125 (line in Coconut source)
    text: str,  #126 (line in Coconut source)
    minScore: float,  #127 (line in Coconut source)
    size: int  #128 (line in Coconut source)
    ) -> T.List[FuzzyMatch]:  #129 (line in Coconut source)
    """
    getMatches :: FuzzySet -> Text -> Double -> Int -> [FuzzyMatch]
    -- the entries that are like a text by their grams of one size, the best ones first
    """  #133 (line in Coconut source)
    _coconut_where_vector_0 = gramVector(text, size)  #141 (line in Coconut source)
    _coconut_where_magnitude_0 = norm(_coconut_where_vector_0.values())  #142 (line in Coconut source)
    _coconut_where_found_0 = fuzzy.items.get(size, ())  #143 (line in Coconut source)
    _coconut_where_by_grams_0 = _best_first([(  #144 (line in Coconut source)
                score / (_coconut_where_magnitude_0 * _coconut_where_found_0[index].vectorMagnitude),  #147 (line in Coconut source)
                _coconut_where_found_0[index].normalizedEntry)  #148 (line in Coconut source)
            for index, score in sorted(matches(fuzzy, _coconut_where_vector_0).items())])  #150 (line in Coconut source)


    return [  #134 (line in Coconut source)
        (score, fuzzy.exactSet[entry])  #135 (line in Coconut source)
        for score, entry in (  #136 (line in Coconut source)
            _by_distance(text, _coconut_where_by_grams_0[:50]) if fuzzy.useLevenshtein else _coconut_where_by_grams_0)  #137 (line in Coconut source)
        if score >= minScore]  #139 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMatches)  #124 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def _by_distance(text: str, found: T.List[FuzzyMatch]) -> T.List[FuzzyMatch]:  #155 (line in Coconut source)
    return _coconut_tail_call_of(_best_first)([(distance(text, entry), entry) for _, entry in found])  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_distance)  #155 (line in Coconut source)


def _best_first(found: T.List[FuzzyMatch]) -> T.List[FuzzyMatch]:  #159 (line in Coconut source)
    if TYPE_CHECKING:  #160 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(-score) for [score, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #160 (line in Coconut source)
    else:  #160 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #160 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_set_name_score = _coconut.unmatched  #160 (line in Coconut source)
                score = _coconut.unmatched  #160 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #160 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #160 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #160 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((score, _))', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #160 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #160 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((score, _))', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)
            _coconut_match_set_name_score = _coconut_match_temp_0[0]  #160 (line in Coconut source)
            if _coconut_match_kwargs:  #160 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((score, _))', _coconut_match_args, _coconut_match_kwargs)  #160 (line in Coconut source)
            score = _coconut_match_set_name_score  #160 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #160 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((score, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)
            return -score  #160 (line in Coconut source)

    return sorted(found, key=((lambda _coconut_lambda_arg_0: ([(-score) for [score, _coconut_wildcard] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_best_first)  #159 (line in Coconut source)


def addMany_(texts: _coconut.typing.Iterable[str], fuzzy: FuzzySet) -> (_coconut.typing.Tuple[T.List[str], FuzzySet]):  #163 (line in Coconut source)
    """
    addMany_ :: MonadState FuzzySet m => [Text] -> m [Text]
    -- here, a function from a set to the texts that weren't in it yet and the new set
    """  #167 (line in Coconut source)
    _coconut_where_sizes_0 = range(fuzzy.gramSizeLower, fuzzy.gramSizeUpper + 1)  #190 (line in Coconut source)
    # (the first of those that are the same in lowercase is the one that's kept)
    _coconut_where_new_0 = {  #192 (line in Coconut source)
        key: same[0]  #193 (line in Coconut source)
        for key, same in collectby(  #194 (line in Coconut source)
            lambda text: "".join(map(toLower, text)), texts  #195 (line in Coconut source)
        ).items()  #196 (line in Coconut source)
        if key not in fuzzy.exactSet}  #197 (line in Coconut source)
    _coconut_where_vectors_0 = {(key, size): gramVector(key, size) for key in _coconut_where_new_0 for size in _coconut_where_sizes_0}  #199 (line in Coconut source)
    _coconut_where_added_0 = {  #200 (line in Coconut source)
        gram: (*infos, *fuzzy.matchDict.get(gram, ()))  #201 (line in Coconut source)
        for gram, infos in collectby(  #202 (line in Coconut source)
            _coconut.operator.itemgetter((0)), (  #203 (line in Coconut source)
                (gram, GramInfo(len(fuzzy.items.get(size, ())) + i, n))  #205 (line in Coconut source)
                for size in  #206 (line in Coconut source)
                _coconut_where_sizes_0 for i, key in enumerate(_coconut_where_new_0)  #207 (line in Coconut source)
                for gram, n in _coconut_where_vectors_0[key, size].items())  #208 (line in Coconut source)
            , _coconut.operator.itemgetter((1))  #209 (line in Coconut source)
        ).items()}  #211 (line in Coconut source)


    return (  #168 (line in Coconut source)
        list(_coconut_where_new_0.values()),  #169 (line in Coconut source)
        FuzzySet(  #170 (line in Coconut source)
            frozendict({**fuzzy.exactSet, **_coconut_where_new_0}),  #171 (line in Coconut source)
            frozendict({**fuzzy.matchDict, **_coconut_where_added_0}),  #172 (line in Coconut source)
            frozendict({  #173 (line in Coconut source)
                    **fuzzy.items, **{  #175 (line in Coconut source)
                        size: fuzzy.items.get(size, ()) + tuple(  #177 (line in Coconut source)
                            (FuzzySetItem(norm(_coconut_where_vectors_0[key, size].values()), key)  #178 (line in Coconut source)
                            for key in _coconut_where_new_0))  #179 (line in Coconut source)
                        for size in _coconut_where_sizes_0}}),  #181 (line in Coconut source)
            fuzzy.gramSizeLower,  #185 (line in Coconut source)
            fuzzy.gramSizeUpper,  #186 (line in Coconut source)
            fuzzy.useLevenshtein))  #187 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addMany_)  #163 (line in Coconut source)


__all__ = [  #215 (line in Coconut source)
    "FuzzySet",  #216 (line in Coconut source)
    "FuzzySetItem",  #217 (line in Coconut source)
    "GramInfo",  #218 (line in Coconut source)
    "FuzzyMatch",  #219 (line in Coconut source)
    "grams",  #220 (line in Coconut source)
    "gramVector",  #221 (line in Coconut source)
    "matches",  #222 (line in Coconut source)
    "getMatches",  #223 (line in Coconut source)
    "addMany_",  #224 (line in Coconut source)
    "normalized",  #225 (line in Coconut source)
    "norm",  #226 (line in Coconut source)
    "distance"]  #227 (line in Coconut source)
