#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x81515b98

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_fitspec.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Test.FitSpec, whose examples are from the fitspec package.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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

from prelude import Just  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.Test.FitSpec import Args  #9 (line in Coconut source)
from prelude.Test.FitSpec import Bindings  #9 (line in Coconut source)
from prelude.Test.FitSpec import Definition  #9 (line in Coconut source)
from prelude.Test.FitSpec import fixargs  #9 (line in Coconut source)
from prelude.Test.FitSpec import mainWith  #9 (line in Coconut source)
from prelude.Test.FitSpec import mutants  #9 (line in Coconut source)
from prelude.Test.FitSpec import mutiers  #9 (line in Coconut source)
from prelude.Test.FitSpec import NestedTuple  #9 (line in Coconut source)
from prelude.Test.FitSpec import Properties  #9 (line in Coconut source)
from prelude.Test.FitSpec import Property  #9 (line in Coconut source)
from prelude.Test.FitSpec import property  #9 (line in Coconut source)
from prelude.Test.FitSpec import report  #9 (line in Coconut source)
from prelude.Test.FitSpec import reportWithExtra  #9 (line in Coconut source)
from prelude.Test.FitSpec import showMutantAsTuple  #9 (line in Coconut source)
from prelude.Test.FitSpec import showMutantBindings  #9 (line in Coconut source)
from prelude.Test.FitSpec import showMutantDefinition  #9 (line in Coconut source)
from prelude.Test.FitSpec import showMutantNested  #9 (line in Coconut source)
from prelude.Test.FitSpec import Word2  #9 (line in Coconut source)
from prelude.Test.FitSpec.Dot import getDotfile  #29 (line in Coconut source)
from prelude.Test.FitSpec.Dot import writeDotfile  #29 (line in Coconut source)
from prelude.Test.FitSpec.Engine import conjectures  #30 (line in Coconut source)
from prelude.Test.FitSpec.Engine import getResults  #30 (line in Coconut source)
from prelude.Test.FitSpec.Engine import getResultsExtraTimeout  #30 (line in Coconut source)
from prelude.Test.FitSpec.Engine import propertiesHold  #30 (line in Coconut source)
from prelude.Test.FitSpec.Engine import propertiesNTests  #30 (line in Coconut source)
from prelude.Test.FitSpec.Engine import propertiesTestsExhausted  #30 (line in Coconut source)
from prelude.Test.FitSpec.Engine import propertyCE  #30 (line in Coconut source)
from prelude.Test.FitSpec.Engine import propertyHolds  #30 (line in Coconut source)
from prelude.Test.FitSpec.Mutable import Mutant  #40 (line in Coconut source)
from prelude.Test.FitSpec.PrettyPrint import above  #41 (line in Coconut source)
from prelude.Test.FitSpec.PrettyPrint import beside  #41 (line in Coconut source)
from prelude.Test.FitSpec.PrettyPrint import columns  #41 (line in Coconut source)
from prelude.Test.FitSpec.PrettyPrint import showEach  #41 (line in Coconut source)
from prelude.Test.FitSpec.PrettyPrint import showTuple  #41 (line in Coconut source)
from prelude.Test.FitSpec.PrettyPrint import table  #41 (line in Coconut source)
from prelude.Test.LeanCheck import tiers  #49 (line in Coconut source)
import pytest  #50 (line in Coconut source)


def _ordered(xs: T.Any) -> bool:  #53 (line in Coconut source)
    return all((x <= y for x, y in windowsof(2, xs)))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordered)  #53 (line in Coconut source)


def _sorting(sort: T.Any) -> _coconut.typing.Sequence[Property]:  #56 (line in Coconut source)
    @_coconut_tco  #56 (line in Coconut source)
    def _coconut_lambda_0(xs: _coconut.typing.Sequence[Word2]):  #57 (line in Coconut source)
        return _coconut_tail_call_of(_ordered)(sort(xs))  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_coconut": lambda: _coconut, "Word2": lambda: Word2})  #56 (line in Coconut source)



    def _coconut_lambda_1(xs: _coconut.typing.Sequence[Word2]):  #58 (line in Coconut source)
        return len(sort(xs)) == len(xs)  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"_coconut": lambda: _coconut, "Word2": lambda: Word2})  #56 (line in Coconut source)



    def _coconut_lambda_2(x: Word2, xs: _coconut.typing.Sequence[Word2]):  #59 (line in Coconut source)
        return (x in sort(xs)) == (x in xs)  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"Word2": lambda: Word2, "_coconut": lambda: _coconut})  #56 (line in Coconut source)



    def _coconut_lambda_3(x: Word2, xs: _coconut.typing.Sequence[Word2]):  #60 (line in Coconut source)
        return (x not in sort(xs)) == (x not in xs)  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"Word2": lambda: Word2, "_coconut": lambda: _coconut})  #56 (line in Coconut source)



    def _coconut_lambda_4(x: Word2, xs: _coconut.typing.Sequence[Word2]):  #61 (line in Coconut source)
        return min([x, *xs]) == sort([x, *xs])[0]  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"Word2": lambda: Word2, "_coconut": lambda: _coconut})  #56 (line in Coconut source)



    return [property(_coconut_lambda_0),  #57 (line in Coconut source)
        property(_coconut_lambda_1),  #58 (line in Coconut source)
        property(_coconut_lambda_2),  #59 (line in Coconut source)
        property(_coconut_lambda_3),  #60 (line in Coconut source)
        property(_coconut_lambda_4)]  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorting)  #56 (line in Coconut source)


def _sorting_by_count(sort: T.Any) -> _coconut.typing.Sequence[Property]:  #65 (line in Coconut source)
    def _coconut_lambda_5(x: Word2, xs: _coconut.typing.Sequence[Word2]):  #67 (line in Coconut source)
        return sort(xs).count(x) == xs.count(x)  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None,  #65 (line in Coconut source)
        lambda: {"Word2": lambda: Word2, "_coconut": lambda: _coconut})  #67 (line in Coconut source)



    return [*_sorting(sort)[:3],  #66 (line in Coconut source)
        property(_coconut_lambda_5)]  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorting_by_count)  #65 (line in Coconut source)


def _negation(negate: T.Any) -> _coconut.typing.Sequence[Property]:  #71 (line in Coconut source)
    def _coconut_lambda_6(p: bool):  #72 (line in Coconut source)
        return negate(negate(p)) == p  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6, None, lambda: {"bool": lambda: bool})  #71 (line in Coconut source)



    def _coconut_lambda_7(p: bool):  #73 (line in Coconut source)
        return negate(negate(negate(p))) == negate(p)  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_7, None, lambda: {"bool": lambda: bool})  #71 (line in Coconut source)



    return [property(_coconut_lambda_6),  #72 (line in Coconut source)
        property(_coconut_lambda_7)]  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_negation)  #71 (line in Coconut source)


def _output(  #77 (line in Coconut source)
    capsys: T.Any,  #78 (line in Coconut source)
    args: Args,  #79 (line in Coconut source)
    f: T.Any,  #80 (line in Coconut source)
    properties: Properties,  #81 (line in Coconut source)
    tp: T.Any,  #82 (line in Coconut source)
    extra: _coconut.typing.Sequence[T.Any]=()  #83 (line in Coconut source)
    ) -> str:  #84 (line in Coconut source)
    unIO(reportWithExtra(extra, args, f, properties, tp))  #85 (line in Coconut source)
    return capsys.readouterr().out  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_output)  #77 (line in Coconut source)


def test_negation(capsys: T.Any) -> None:  #89 (line in Coconut source)
    args = Args(names=["not p",])  #90 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool], bool]  #106 (line in Coconut source)
    assert _output(capsys, args, (_coconut.operator.not_), _negation, _coconut.Annotated['_coconut.typing.Callable[[bool], bool]', _coconut_type_expr_0]) == r"""
Incomplete and non-minimal specification based on
2 test cases for each of properties 1 and 2
(test cases exhausted)
for each of 3 mutant variations (exhausted).

1 survivors (66% killed), smallest:
  \p -> case p of
          False -> False
          True -> True
          _ -> not p

apparent minimal property subsets:  {1}
No conjectures.

"""[1:]  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_negation)  #89 (line in Coconut source)


def test_sorting(capsys: T.Any) -> None:  #109 (line in Coconut source)
    args = fixargs(400, 400)._replace(names=["sort xs",])  #110 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[_coconut.typing.Sequence[Word2]], _coconut.typing.Sequence[Word2]]  #123 (line in Coconut source)
    assert _output(capsys, args, sorted, _sorting, _coconut.Annotated['_coconut.typing.Callable[[_coconut.typing.Sequence[Word2]], _coconut.typing.Sequence[Word2]]', _coconut_type_expr_1]) == """
Apparent complete but non-minimal specification based on
400 test cases for each of properties 1, 2, 3, 4 and 5
for each of 400 mutant variations.

0 survivors (100% killed).

apparent minimal property subsets:  {1,2,3} {1,2,4} {2,3,5} {2,4,5}
conjectures:  {3}    =  {4}     95% killed (weak)
              {3,5} ==> {1}     96% killed (weak)
              {2,5} ==> {1}     98% killed (weak)

"""[1:]  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sorting)  #109 (line in Coconut source)


def test_verbose(capsys: T.Any) -> None:  #126 (line in Coconut source)
    args = fixargs(300, 300)._replace(names=["sort xs",], verbose=True, rows=3)  #127 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[_coconut.typing.Sequence[Word2]], _coconut.typing.Sequence[Word2]]  #128 (line in Coconut source)
    shown = _output(capsys, args, sorted, _sorting_by_count, _coconut.Annotated['_coconut.typing.Callable[[_coconut.typing.Sequence[Word2]], _coconut.typing.Sequence[Word2]]', _coconut_type_expr_2])  #128 (line in Coconut source)
    assert shown.split("\n\n")[1:] == [  #129 (line in Coconut source)
        "Property          #Survivors   Smallest or simplest\n"  #130 (line in Coconut source)
        + " sets              (%Killed)    surviving mutant",  #131 (line in Coconut source)
        "{1,2,3} {1,2,4}   0 (100%)",  #132 (line in Coconut source)
        "{1,4}             1 (99%)      \\xs -> case xs of\n"  #133 (line in Coconut source)
        + "                                        [0,3] -> [0]\n"  #134 (line in Coconut source)
        + "                                        _ -> sort xs",  #135 (line in Coconut source)
        "{2,3} {2,4}       2 (99%)      \\xs -> case xs of\n"  #136 (line in Coconut source)
        + "                                        [0,1] -> [1,0]\n"  #137 (line in Coconut source)
        + "                                        _ -> sort xs",  #138 (line in Coconut source)
        "Conjectures:\n"  #139 (line in Coconut source)
        + "{4}   ==> {3}       99% killed (weak)\n"  #140 (line in Coconut source)
        + "{2,3}  =  {2,4}     99% killed (weak)",  #141 (line in Coconut source)
        ""]  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_verbose)  #126 (line in Coconut source)


def test_the_original_has_to_have_the_properties(capsys: T.Any) -> None:  #146 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #147 (line in Coconut source)
        if TYPE_CHECKING:  #147 (line in Coconut source)
            size = _coconut.typing.cast(_coconut.typing.Any, None)  #149 (line in Coconut source)
        else:  #149 (line in Coconut source)
            try: size = _coconut_lambda_locals_0['size'] if 'size' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #149 (line in Coconut source)
            except _coconut.NameError: pass  #149 (line in Coconut source)
        def _coconut_lambda_8(xs: _coconut.typing.Sequence[int]):  #149 (line in Coconut source)
            return size(xs) == 0  #149 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_8, None,  #147 (line in Coconut source)
                lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #149 (line in Coconut source)




        return _coconut_lambda_8  #147 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[_coconut.typing.Sequence[int]], int]  #147 (line in Coconut source)
    unIO(  #147 (line in Coconut source)
        report(  #148 (line in Coconut source)
            len, lambda size: [property(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: size, )))),], _coconut.Annotated['_coconut.typing.Callable[[_coconut.typing.Sequence[int]], int]', _coconut_type_expr_3]))  #149 (line in Coconut source)
    assert capsys.readouterr().out == (  #152 (line in Coconut source)
        "ERROR: The original function-set does not follow property set for 1000 tests\n"  #153 (line in Coconut source)
        + "Counter-example to property 1:  [0]\n"  #154 (line in Coconut source)
        + "Aborting.\n")  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_the_original_has_to_have_the_properties)  #146 (line in Coconut source)


def _plus_and_negate(functions: T.Any) -> _coconut.typing.Sequence[Property]:  #159 (line in Coconut source)
    def _coconut_lambda_9(x: int, y: int):  #160 (line in Coconut source)
        return functions[0](x, y) == functions[0](y, x)  #160 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_9, None, lambda: {"int": lambda: int})  #159 (line in Coconut source)



    def _coconut_lambda_10(x: int):  #161 (line in Coconut source)
        return functions[1](x) == -x  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_10, None, lambda: {"int": lambda: int})  #159 (line in Coconut source)



    return [property(_coconut_lambda_9),  #160 (line in Coconut source)
        property(_coconut_lambda_10)]  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plus_and_negate)  #159 (line in Coconut source)


def test_several_functions(capsys: T.Any) -> None:  #165 (line in Coconut source)
    args = fixargs(60, 60)._replace(names=["x + y", "negate x"])  #166 (line in Coconut source)
    functions = ((_coconut.operator.add), _coconut_partial((_coconut_minus), 0))  #167 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[_coconut.typing.Callable[[int, int], int], _coconut.typing.Callable[[int], int]])  #168 (line in Coconut source)
    tp = _coconut.Annotated['(_coconut.tuple[_coconut.typing.Callable[[int, int], int], _coconut.typing.Callable[[int], int]])', _coconut_type_expr_4]  #168 (line in Coconut source)
    shown = [  #169 (line in Coconut source)
        _output(capsys, args._replace(**changes), functions, _plus_and_negate, tp).split(  #170 (line in Coconut source)
            "\n\n"  #171 (line in Coconut source)
        )[1]  #172 (line in Coconut source)
        for changes in [  #173 (line in Coconut source)
            {}, {"showMutantAs": NestedTuple()}, {"showMutantAs": Definition()},  #174 (line in Coconut source)
            {"showMutantAs": Bindings()}]]  #175 (line in Coconut source)
    first = shown[0].splitlines()[0]  #178 (line in Coconut source)
    assert first.endswith("% killed), smallest:")  #179 (line in Coconut source)
    assert [s.splitlines()[1:] for s in shown] == [[  #180 (line in Coconut source)
            r"  ( \x y -> case (x,y) of",  #182 (line in Coconut source)
            "              (0,0) -> 1",  #183 (line in Coconut source)
            "              _ -> x + y",  #184 (line in Coconut source)
            "  , negate )"], [  #185 (line in Coconut source)
            r"  ( \x -> case x of",  #188 (line in Coconut source)
            r"            0 -> \y -> case y of",  #189 (line in Coconut source)
            "                         0 -> 1",  #190 (line in Coconut source)
            "                         _ -> (+) x y",  #191 (line in Coconut source)
            "            _ -> (+) x",  #192 (line in Coconut source)
            "  , negate )"],  #193 (line in Coconut source)
        ["  0 +- 0 = 1", "  x +- y = x + y"],  #195 (line in Coconut source)
        ["  0 + 0 = 1",]]  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_several_functions)  #165 (line in Coconut source)


def test_extra_mutants(capsys: T.Any) -> None:  #200 (line in Coconut source)
    def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #201 (line in Coconut source)
        if TYPE_CHECKING:  #201 (line in Coconut source)
            plus = _coconut.typing.cast(_coconut.typing.Any, None)  #201 (line in Coconut source)
        else:  #206 (line in Coconut source)
            try: plus = _coconut_lambda_locals_1['plus'] if 'plus' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #206 (line in Coconut source)
            except _coconut.NameError: pass  #206 (line in Coconut source)
        def _coconut_lambda_11(x: int, y: int):  #206 (line in Coconut source)
            return plus(x, y) == plus(y, x)  #206 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_11, None, lambda: {"int": lambda: int})  #201 (line in Coconut source)




        return _coconut_lambda_11  #201 (line in Coconut source)
    def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #201 (line in Coconut source)
        if TYPE_CHECKING:  #201 (line in Coconut source)
            plus = _coconut.typing.cast(_coconut.typing.Any, None)  #201 (line in Coconut source)
        else:  #207 (line in Coconut source)
            try: plus = _coconut_lambda_locals_2['plus'] if 'plus' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #207 (line in Coconut source)
            except _coconut.NameError: pass  #207 (line in Coconut source)
        def _coconut_lambda_12(x: int):  #207 (line in Coconut source)
            return plus(x, 0) == x  #207 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_12, None, lambda: {"int": lambda: int})  #201 (line in Coconut source)




        return _coconut_lambda_12  #201 (line in Coconut source)
    _coconut_type_expr_5 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int, int], int]  #201 (line in Coconut source)
    shown = _output(  #201 (line in Coconut source)
        capsys,  #202 (line in Coconut source)
        fixargs(20, 20)._replace(rows=9),  #203 (line in Coconut source)
        (_coconut.operator.add),  #204 (line in Coconut source)
        (lambda plus: [  #205 (line in Coconut source)
            property(_coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: plus, )))),  #206 (line in Coconut source)
            property(_coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: plus, ))))]), _coconut.Annotated['_coconut.typing.Callable[[int, int], int]', _coconut_type_expr_5],  #207 (line in Coconut source)
        [max, lambda x, y: x + y + (x * y > 50), lambda x, y: (x if x else y)])  #210 (line in Coconut source)
    assert "for each of 23 mutant variations." in shown, TYPE_CHECKING or _coconut_assert_msg('"for each of 23 mutant variations." in shown', 'shown', shown)  #212 (line in Coconut source)
    # (the one that differs for large numbers survives)
    assert "(1,51) -> 53" in shown, TYPE_CHECKING or _coconut_assert_msg('"(1,51) -> 53" in shown', 'shown', shown)  #214 (line in Coconut source)
    assert r"\x y -> case (x,y) of" in shown, TYPE_CHECKING or _coconut_assert_msg('r"\\x y -> case (x,y) of" in shown', 'shown', shown)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_extra_mutants)  #200 (line in Coconut source)


def test_types_from_annotations() -> None:  #218 (line in Coconut source)
    def double(x: int) -> int:  #219 (line in Coconut source)
        return 2 * x  #219 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(double, None, lambda: {"int": lambda: int})  #219 (line in Coconut source)


    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #220 (line in Coconut source)
        if TYPE_CHECKING:  #220 (line in Coconut source)
            f = _coconut.typing.cast(_coconut.typing.Any, None)  #220 (line in Coconut source)
        else:  #220 (line in Coconut source)
            try: f = _coconut_lambda_locals_3['f'] if 'f' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #220 (line in Coconut source)
            except _coconut.NameError: pass  #220 (line in Coconut source)
        def _coconut_lambda_13(x: int):  #220 (line in Coconut source)
            return f(x) % 2 == 0  #220 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_13, None, lambda: {"int": lambda: int})  #220 (line in Coconut source)




        return _coconut_lambda_13  #220 (line in Coconut source)
    results = getResults(double, lambda f: [property(_coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: f, )))),], 50, 50)  #220 (line in Coconut source)
    assert results[0].sets == [[1,],]  #221 (line in Coconut source)
    assert results[0].totalMutants == 50, TYPE_CHECKING or _coconut_assert_msg('results[0].totalMutants == 50', 'results[0].totalMutants', results[0].totalMutants)  #222 (line in Coconut source)
    assert all((results[0].survivors[0](x) % 2 == 0 for x in range(9)))  #223 (line in Coconut source)
    assert results[0].mutantsExhausted is False, TYPE_CHECKING or _coconut_assert_msg('results[0].mutantsExhausted is False', 'results[0].mutantsExhausted', results[0].mutantsExhausted)  #224 (line in Coconut source)
    assert conjectures(results) == []  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types_from_annotations)  #218 (line in Coconut source)


def test_timeout() -> None:  #228 (line in Coconut source)
    _coconut_type_expr_6 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[_coconut.typing.Sequence[Word2]], _coconut.typing.Sequence[Word2]]  #229 (line in Coconut source)
    results = getResultsExtraTimeout(  #229 (line in Coconut source)
        0.3, [], sorted, _sorting, 30, 30, _coconut.Annotated['_coconut.typing.Callable[[_coconut.typing.Sequence[Word2]], _coconut.typing.Sequence[Word2]]', _coconut_type_expr_6])  #230 (line in Coconut source)
    assert results[0].maxTests >= 30, TYPE_CHECKING or _coconut_assert_msg('results[0].maxTests >= 30', 'results[0].maxTests', results[0].maxTests)  #232 (line in Coconut source)
    assert results[0].totalMutants >= 30, TYPE_CHECKING or _coconut_assert_msg('results[0].totalMutants >= 30', 'results[0].totalMutants', results[0].totalMutants)  #233 (line in Coconut source)
    # (there's no more to try, so it doesn't take as long as it could)
    _coconut_type_expr_7 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool], bool]  #235 (line in Coconut source)
    negation = getResultsExtraTimeout(  #235 (line in Coconut source)
        1000, [], (_coconut.operator.not_), _negation, 9, 9, _coconut.Annotated['_coconut.typing.Callable[[bool], bool]', _coconut_type_expr_7])  #236 (line in Coconut source)
    assert negation[0].mutantsExhausted  #238 (line in Coconut source)
    assert [(r.sets, r.nSurvivors) for r in negation] == [([[1,],], 1), ([[2,],], 3), ([[],], 3)] or (  #239 (line in Coconut source)
        len(negation) == 2)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeout)  #228 (line in Coconut source)


def test_properties() -> None:  #244 (line in Coconut source)
    props = _sorting(sorted)  #245 (line in Coconut source)
    assert propertiesHold(50, props)  #246 (line in Coconut source)
    assert propertiesNTests(50, [*props[:1], *_negation(_coconut.operator.not_)]) == [50, 2, 2]  #247 (line in Coconut source)
    assert propertiesTestsExhausted(50, [*props[:1], *_negation(_coconut.operator.not_)]) == [  #248 (line in Coconut source)
        False,  #249 (line in Coconut source)
        True,  #250 (line in Coconut source)
        True]  #251 (line in Coconut source)
    def _coconut_lambda_14(xs: _coconut.typing.Sequence[int]):  #253 (line in Coconut source)
        return xs[0] == 0  #253 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_14, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #253 (line in Coconut source)



    broken = property(_coconut_lambda_14)  #253 (line in Coconut source)
    assert propertyCE(9, broken) == Just("[]")  #254 (line in Coconut source)
    assert not propertyHolds(9, broken)  #255 (line in Coconut source)
    def _coconut_lambda_15(x: int):  #256 (line in Coconut source)
        def _coconut_lambda_16(y: int):  #256 (line in Coconut source)
            return x + y == y + x  #256 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_16, None, lambda: {"int": lambda: int})  #256 (line in Coconut source)




        return _coconut_lambda_16  #256 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_15, None, lambda: {"int": lambda: int})  #256 (line in Coconut source)



    curried_ = property(_coconut_lambda_15)  #256 (line in Coconut source)
    assert propertyCE(50, curried_) == nothing  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_properties)  #244 (line in Coconut source)


def test_command_line(capsys: T.Any, monkeypatch: T.Any) -> None:  #260 (line in Coconut source)
    monkeypatch.setattr(  #261 (line in Coconut source)
        "sys.argv", ["x", "-m2", "-n", "1", "-t0", "--showmutantas=bindings"])  #262 (line in Coconut source)
    _coconut_type_expr_8 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool], bool]  #264 (line in Coconut source)
    unIO(mainWith(Args(names=["not p",]), (_coconut.operator.not_), _negation, _coconut.Annotated['_coconut.typing.Callable[[bool], bool]', _coconut_type_expr_8]))  #264 (line in Coconut source)
    shown = capsys.readouterr().out  #265 (line in Coconut source)
    assert "1 test case for each of properties 1 and 2\nfor each of 2 mutant variations.\n" in shown, TYPE_CHECKING or _coconut_assert_msg('"1 test case for each of properties 1 and 2\\nfor each of 2 mutant variations.\\n" in shown', 'shown', shown)  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_command_line)  #260 (line in Coconut source)


def test_mutiers() -> None:  #272 (line in Coconut source)
    assert [*_coconut_iter_getitem(mutiers(2, int), _coconut.slice(None, 4)),] == [[2,], [0,], [1,], [-1,]]  #273 (line in Coconut source)
    assert [*mutants(False),] == [False, True]  #274 (line in Coconut source)
    assert [*mutants((False, True)),] == [  #275 (line in Coconut source)
        (False, True),  #276 (line in Coconut source)
        (False, False),  #277 (line in Coconut source)
        (True, True),  #278 (line in Coconut source)
        (True, False)]  #279 (line in Coconut source)
    _coconut_type_expr_9 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[bool], bool]  #281 (line in Coconut source)
    functions = [*mutants((_coconut.operator.not_), _coconut.Annotated['_coconut.typing.Callable[[bool], bool]', _coconut_type_expr_9]),]  #281 (line in Coconut source)
    assert [(f(False), f(True)) for f in functions] == [  #282 (line in Coconut source)
        (True, False), (False, False), (True, True), (False, True)]  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mutiers)  #272 (line in Coconut source)


@pytest.mark.parametrize("value", [[], [False,], [0, 1], (), 3])  #287 (line in Coconut source)
@_coconut_lazy_annotated  #288 (line in Coconut source)
def test_mutants_are_the_values_of_a_type(value: T.Any) -> None:  #288 (line in Coconut source)
    _coconut_type_expr_10 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bool]  #289 (line in Coconut source)
    _coconut_type_expr_11 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #289 (line in Coconut source)
    tp = (_coconut.Annotated['_coconut.typing.Sequence[bool]', _coconut_type_expr_10]  #289 (line in Coconut source)
        if value in ([], [False,]) else _coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_11]  #291 (line in Coconut source)
        if (_coconut.isinstance)(value, list)  #293 (line in Coconut source)
        else None)  #294 (line in Coconut source)
    found = [*_coconut_iter_getitem(mutants(value, tp), _coconut.slice(None, 100)),]  #296 (line in Coconut source)
    usual = [*_coconut_iter_getitem(flatten(tiers((type(value) if tp is None else tp)) if value != () else [[(),],]), _coconut.slice(None, 100)),]  #297 (line in Coconut source)
    assert found[0] == value, TYPE_CHECKING or _coconut_assert_msg('found[0] == value', 'found[0]', found[0], 'value', value)  #298 (line in Coconut source)
    assert sorted(_coconut.map(repr, found)) == sorted(_coconut.map(repr, usual)) or len(found) == 100  #299 (line in Coconut source)



def test_functions_are_all_different() -> None:  #302 (line in Coconut source)
    _coconut_type_expr_12 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int, _coconut.typing.Sequence[int]], _coconut.typing.Sequence[int]]  #303 (line in Coconut source)
    found = [*_coconut_iter_getitem(mutants(lambda x, y: [x, *y], _coconut.Annotated['_coconut.typing.Callable[[int, _coconut.typing.Sequence[int]], _coconut.typing.Sequence[int]]', _coconut_type_expr_12]), _coconut.slice(None, 200)),]  #303 (line in Coconut source)
    _coconut_type_expr_13 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int, _coconut.typing.Sequence[int]], _coconut.typing.Sequence[int]]  #304 (line in Coconut source)
    shown = [  #304 (line in Coconut source)
        showMutantAsTuple([], found[0], f, _coconut.Annotated['_coconut.typing.Callable[[int, _coconut.typing.Sequence[int]], _coconut.typing.Sequence[int]]', _coconut_type_expr_13]) for f in found]  #305 (line in Coconut source)
    assert shown[0] == "f", TYPE_CHECKING or _coconut_assert_msg('shown[0] == "f"', 'shown[0]', shown[0])  #307 (line in Coconut source)
    assert len(frozenset(shown)) == 200  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functions_are_all_different)  #302 (line in Coconut source)


def test_mutant() -> None:  #311 (line in Coconut source)
    f = Mutant(lambda x, y: x + y, 2, [((1, 2), 7),])  #312 (line in Coconut source)
    assert [f(1, 2), f(2, 1), f(1)(2), f(1)(1)] == [7, 3, 7, 2]  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mutant)  #311 (line in Coconut source)


def test_showing_mutants() -> None:  #316 (line in Coconut source)
    assert showMutantAsTuple(["x",], 1, 1) == "x"  #317 (line in Coconut source)
    assert showMutantAsTuple(["x",], 1, 2) == "2"  #318 (line in Coconut source)
    assert showMutantAsTuple(["x", "y"], (1, True), (1, False)) == "(x,False)"  #319 (line in Coconut source)
    swap = lambda pair: (pair[1], pair[0])  #320 (line in Coconut source)
    wrong = Mutant(swap, 1, [(((0, False),), (True, 0)),])  #321 (line in Coconut source)
    _coconut_type_expr_14 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[(_coconut.typing.Tuple[int, bool])], (_coconut.typing.Tuple[bool, int])]  #322 (line in Coconut source)
    tp = _coconut.Annotated['_coconut.typing.Callable[[(_coconut.tuple[int, bool])], (_coconut.tuple[bool, int])]', _coconut_type_expr_14]  #322 (line in Coconut source)
    assert showMutantDefinition(["f x",], swap, wrong, tp) == (  #323 (line in Coconut source)
        "f' (0,False) = (True,0)\nf' x         = f x\n")  #324 (line in Coconut source)
    append = lambda xs, ys: [*xs, *ys]  #326 (line in Coconut source)
    lost = Mutant(append, 2, [(([0,], [1,]), []),])  #327 (line in Coconut source)
    _coconut_type_expr_15 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[_coconut.typing.Sequence[int], _coconut.typing.Sequence[int]], _coconut.typing.Sequence[int]]  #328 (line in Coconut source)
    lists = _coconut.Annotated['_coconut.typing.Callable[[_coconut.typing.Sequence[int], _coconut.typing.Sequence[int]], _coconut.typing.Sequence[int]]', _coconut_type_expr_15]  #328 (line in Coconut source)
    assert showMutantBindings(["xs ++ ys",], append, lost, lists) == "[0] ++ [1] = []\n"  #329 (line in Coconut source)
    assert showMutantDefinition(["(++) xs ys",], append, lost, lists) == (  #330 (line in Coconut source)
        "(++-) [0] [1] = []\n(++-) xs  ys  = (++) xs ys\n")  #331 (line in Coconut source)
    assert showMutantBindings(["`append` xs ys",], append, lost, lists) == (  #333 (line in Coconut source)
        "[0] `append` [1] = []\n")  #334 (line in Coconut source)
    assert showMutantNested(["f",], append, append, lists) == "f"  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_showing_mutants)  #316 (line in Coconut source)


def test_dot(tmp_path: T.Any) -> None:  #339 (line in Coconut source)
    _coconut_type_expr_16 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[_coconut.typing.Sequence[Word2]], _coconut.typing.Sequence[Word2]]  #340 (line in Coconut source)
    arguments = ([], 200, 200, sorted, _sorting_by_count, _coconut.Annotated['_coconut.typing.Callable[[_coconut.typing.Sequence[Word2]], _coconut.typing.Sequence[Word2]]', _coconut_type_expr_16])  #340 (line in Coconut source)
    shown = getDotfile(*arguments)  #341 (line in Coconut source)
    assert shown.startswith('digraph G {\n"[2,3] [2,4]" -> "[4]" [ color = grey ]\n')  #342 (line in Coconut source)
    assert '"[1,2]" -> "[1]" [ color = grey ]\n' in shown, TYPE_CHECKING or _coconut_assert_msg('\'"[1,2]" -> "[1]" [ color = grey ]\\n\' in shown', 'shown', shown)  #343 (line in Coconut source)
    unIO(writeDotfile(str(tmp_path / "x.dot"), *arguments))  #344 (line in Coconut source)
    assert (tmp_path / "x.dot").read_text(encoding="utf-8") == shown  #345 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dot)  #339 (line in Coconut source)


def test_pretty_printing() -> None:  #348 (line in Coconut source)
    assert ((beside)("ab\nc", "x\ny\nz")) == "abx\nc y\n  z\n"  #349 (line in Coconut source)
    assert (above("a", "b"), above("a\n", "b")) == ("a\nb", "a\nb")  #350 (line in Coconut source)
    assert table(" ", [["a", "b\nc"], ["ddd",]]) == "a   b\n    c\nddd\n"  #351 (line in Coconut source)
    assert table(" ", []) == ""  #352 (line in Coconut source)
    assert columns("|", ["a\nbc", "d"]) == "a |d\nbc|\n"  #353 (line in Coconut source)
    assert [showTuple(xs) for xs in [[], ["a",], ["a", "b"]]] == ["", "a", "(a,b)"]  #354 (line in Coconut source)
    assert [showEach("property", xs) for xs in [[1,], [1, 2, 3]]] == [  #355 (line in Coconut source)
        "property 1", "each of properties 1, 2 and 3"]  #356 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pretty_printing)  #348 (line in Coconut source)
