#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf141dcf7

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/FuzzySet/Simple.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.FuzzySet.Simple: fuzzy sets as values, which functions make new ones from (the
fuzzyset package).

    names = fromList(["Bruce Wayne", "Charlie Chan", "Nero Wolfe"])
    closestMatch("nero wolf", names) == Just("Nero Wolfe")

Texts are compared by their grams (the parts of them that are two or three characters
long), and those that share the most by their edit distance too, unless the set was made
without it.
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Data.Char import toLower  #16 (line in Coconut source)
from prelude.Data.FuzzySet.Internal import FuzzyMatch  #17 (line in Coconut source)
from prelude.Data.FuzzySet.Internal import FuzzySet  #17 (line in Coconut source)
from prelude.Data.FuzzySet.Internal import addMany_  #17 (line in Coconut source)
from prelude.Data.FuzzySet.Internal import getMatches  #17 (line in Coconut source)




@_coconut_tco  #23 (line in Coconut source)
def emptySet(gramSizeLower: int, gramSizeUpper: int, useLevenshtein: bool) -> FuzzySet:  #23 (line in Coconut source)
    """
    emptySet :: Int -> Int -> Bool -> FuzzySet
    -- with the least and the greatest length of the grams, and whether to use the edit
    --  distance
    """  #28 (line in Coconut source)
    return _coconut_tail_call_of(FuzzySet)(  #29 (line in Coconut source)
        frozendict(),  #30 (line in Coconut source)
        frozendict(),  #31 (line in Coconut source)
        frozendict(),  #32 (line in Coconut source)
        gramSizeLower,  #33 (line in Coconut source)
        gramSizeUpper,  #34 (line in Coconut source)
        useLevenshtein)  #35 (line in Coconut source)


#: defaultSet :: FuzzySet
#: -- an empty set with grams of 2 and 3, that uses the edit distance
if not TYPE_CHECKING: _coconut_lazy_annotate_def(emptySet)  #23 (line in Coconut source)


defaultSet: FuzzySet = emptySet(2, 3, True)  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def fromList(texts: _coconut.typing.Iterable[str]) -> FuzzySet:  #44 (line in Coconut source)
    """
    fromList :: [Text] -> FuzzySet
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(addMany)(texts, defaultSet)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #44 (line in Coconut source)


def addToSet(text: str, fuzzy: FuzzySet) -> (_coconut.typing.Tuple[bool, FuzzySet]):  #51 (line in Coconut source)
    """
    addToSet :: Text -> FuzzySet -> (Bool, FuzzySet)
    -- says whether the text is new. (Each call copies the set, so use addMany for many)
    """  #55 (line in Coconut source)
    _coconut_where_new_0, _coconut_where_changed_0 = addManyToSet([text,], fuzzy)  #57 (line in Coconut source)


    return (bool(_coconut_where_new_0), _coconut_where_changed_0)  #56 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(addToSet)  #51 (line in Coconut source)


def add(text: str, fuzzy: FuzzySet) -> FuzzySet:  #60 (line in Coconut source)
    """
    add :: Text -> FuzzySet -> FuzzySet
    """  #63 (line in Coconut source)
    return addToSet(text, fuzzy)[1]  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(add)  #60 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def _coconut_op_U3e_U2b_U3c(fuzzy: FuzzySet, text: str) -> FuzzySet:  #67 (line in Coconut source)
    """
    (>+<) :: FuzzySet -> Text -> FuzzySet
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(add)(text, fuzzy)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3e_U2b_U3c)  #67 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def addManyToSet(texts: _coconut.typing.Iterable[str], fuzzy: FuzzySet) -> (_coconut.typing.Tuple[T.List[str], FuzzySet]):  #74 (line in Coconut source)
    """
    addManyToSet :: [Text] -> FuzzySet -> ([Text], FuzzySet)
    -- also gives those that weren't in the set yet
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(addMany_)(texts, fuzzy)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addManyToSet)  #74 (line in Coconut source)


def addMany(texts: _coconut.typing.Iterable[str], fuzzy: FuzzySet) -> FuzzySet:  #82 (line in Coconut source)
    """
    addMany :: [Text] -> FuzzySet -> FuzzySet
    """  #85 (line in Coconut source)
    return addManyToSet(texts, fuzzy)[1]  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addMany)  #82 (line in Coconut source)


def findMin(minScore: float, text: str, fuzzy: FuzzySet) -> T.List[FuzzyMatch]:  #89 (line in Coconut source)
    """
    findMin :: Double -> Text -> FuzzySet -> [FuzzyMatch]
    -- the entries with at least that score, the best ones first. Longer grams are tried
    --  before shorter ones, and an entry that's the same in lowercase is the only result
    """  #94 (line in Coconut source)
    _coconut_where_key_0 = "".join(map(toLower, text))  #101 (line in Coconut source)


    return [(1.0, fuzzy.exactSet[_coconut_where_key_0]),] if _coconut_where_key_0 in fuzzy.exactSet else (  #95 (line in Coconut source)
        (next)(  #99 (line in Coconut source)
        (filter)(bool,  #98 (line in Coconut source)
        (map)(_coconut_partial(getMatches, fuzzy, _coconut_where_key_0, minScore),  #97 (line in Coconut source)
        range(fuzzy.gramSizeUpper, fuzzy.gramSizeLower - 1, -1))), []))  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMin)  #89 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def findOneMin(minScore: float, text: str, fuzzy: FuzzySet) -> Maybe[FuzzyMatch]:  #104 (line in Coconut source)
    """
    findOneMin :: Double -> Text -> FuzzySet -> Maybe FuzzyMatch
    """  #107 (line in Coconut source)
    _coconut_where_found_0 = findMin(minScore, text, fuzzy)  #109 (line in Coconut source)


    if _coconut_where_found_0:  #108 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_found_0[0])  #108 (line in Coconut source)
    return nothing  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findOneMin)  #104 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def closestMatchMin(minScore: float, text: str, fuzzy: FuzzySet) -> Maybe[str]:  #112 (line in Coconut source)
    """
    closestMatchMin :: Double -> Text -> FuzzySet -> Maybe Text
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(findOneMin(minScore, text, fuzzy).__fmap__)(_coconut.operator.itemgetter((1)))  #116 (line in Coconut source)


#: -- the least score that find, findOne, and closestMatch accept
if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestMatchMin)  #112 (line in Coconut source)


_MIN_SCORE = 0.33  #120 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def find(text: str, fuzzy: FuzzySet) -> T.List[FuzzyMatch]:  #123 (line in Coconut source)
    """
    find :: Text -> FuzzySet -> [FuzzyMatch]
    -- the entries with a score of at least 0.33
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(findMin)(_MIN_SCORE, text, fuzzy)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #123 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def findOne(text: str, fuzzy: FuzzySet) -> Maybe[FuzzyMatch]:  #131 (line in Coconut source)
    """
    findOne :: Text -> FuzzySet -> Maybe FuzzyMatch
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(findOneMin)(_MIN_SCORE, text, fuzzy)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findOne)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def closestMatch(text: str, fuzzy: FuzzySet) -> Maybe[str]:  #138 (line in Coconut source)
    """
    closestMatch :: Text -> FuzzySet -> Maybe Text
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(closestMatchMin)(_MIN_SCORE, text, fuzzy)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closestMatch)  #138 (line in Coconut source)


def values(fuzzy: FuzzySet) -> T.List[str]:  #145 (line in Coconut source)
    """
    values :: FuzzySet -> [Text]
    """  #148 (line in Coconut source)
    return list(fuzzy.exactSet.values())  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(values)  #145 (line in Coconut source)


def size(fuzzy: FuzzySet) -> int:  #152 (line in Coconut source)
    """
    size :: FuzzySet -> Int
    """  #155 (line in Coconut source)
    return len(fuzzy.exactSet)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #152 (line in Coconut source)


def isEmpty(fuzzy: FuzzySet) -> bool:  #159 (line in Coconut source)
    """
    isEmpty :: FuzzySet -> Bool
    """  #162 (line in Coconut source)
    return not fuzzy.exactSet  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmpty)  #159 (line in Coconut source)


__all__ = [  #166 (line in Coconut source)
    "FuzzySet",  #167 (line in Coconut source)
    "FuzzyMatch",  #168 (line in Coconut source)
    "emptySet",  #169 (line in Coconut source)
    "defaultSet",  #170 (line in Coconut source)
    "fromList",  #171 (line in Coconut source)
    "addToSet",  #172 (line in Coconut source)
    "add",  #173 (line in Coconut source)
    "addManyToSet",  #174 (line in Coconut source)
    "addMany", "_coconut_op_U3e_U2b_U3c",  #175 (line in Coconut source)
    "findMin",  #177 (line in Coconut source)
    "findOneMin",  #178 (line in Coconut source)
    "closestMatchMin",  #179 (line in Coconut source)
    "find",  #180 (line in Coconut source)
    "findOne",  #181 (line in Coconut source)
    "closestMatch",  #182 (line in Coconut source)
    "values",  #183 (line in Coconut source)
    "size",  #184 (line in Coconut source)
    "isEmpty"]  #185 (line in Coconut source)
