#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa7218309

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_optparse2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the rest of Options.Applicative: help layout, groups, preferences, policies, suggestions, and completion."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import subprocess  #3 (line in Coconut source)
import sys  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from pathlib import Path  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude import Just  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import unIO  #10 (line in Coconut source)
from prelude import fmap  #10 (line in Coconut source)
from prelude import pure  #10 (line in Coconut source)
from prelude import bind  #10 (line in Coconut source)
from prelude import liftA2  #10 (line in Coconut source)
from prelude import mconcat  #10 (line in Coconut source)
from prelude.Control.Applicative import liftA3  #11 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a_U2a_U3e  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #12 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #13 (line in Coconut source)
from prelude.Options.Applicative import ParserPrefs  #14 (line in Coconut source)
from prelude.Options.Applicative import ErrorMsg  #14 (line in Coconut source)
from prelude.Options.Applicative import InfoMsg  #14 (line in Coconut source)
from prelude.Options.Applicative import ShowHelpText  #14 (line in Coconut source)
from prelude.Options.Applicative import Success  #14 (line in Coconut source)
from prelude.Options.Applicative import Failure  #14 (line in Coconut source)
from prelude.Options.Applicative import CompletionInvoked  #14 (line in Coconut source)
from prelude.Options.Applicative import overFailure  #14 (line in Coconut source)
from prelude.Options.Applicative import auto  #14 (line in Coconut source)
from prelude.Options.Applicative import readerError  #14 (line in Coconut source)
from prelude.Options.Applicative import long  #14 (line in Coconut source)
from prelude.Options.Applicative import short  #14 (line in Coconut source)
from prelude.Options.Applicative import metavar  #14 (line in Coconut source)
from prelude.Options.Applicative import help  #14 (line in Coconut source)
from prelude.Options.Applicative import helpDoc  #14 (line in Coconut source)
from prelude.Options.Applicative import value  #14 (line in Coconut source)
from prelude.Options.Applicative import hidden  #14 (line in Coconut source)
from prelude.Options.Applicative import style  #14 (line in Coconut source)
from prelude.Options.Applicative import noArgError  #14 (line in Coconut source)
from prelude.Options.Applicative import command  #14 (line in Coconut source)
from prelude.Options.Applicative import commandGroup  #14 (line in Coconut source)
from prelude.Options.Applicative import completeWith  #14 (line in Coconut source)
from prelude.Options.Applicative import completer  #14 (line in Coconut source)
from prelude.Options.Applicative import mkCompleter  #14 (line in Coconut source)
from prelude.Options.Applicative import listIOCompleter  #14 (line in Coconut source)
from prelude.Options.Applicative import argument  #14 (line in Coconut source)
from prelude.Options.Applicative import option  #14 (line in Coconut source)
from prelude.Options.Applicative import strOption  #14 (line in Coconut source)
from prelude.Options.Applicative import flag_  #14 (line in Coconut source)
from prelude.Options.Applicative import switch  #14 (line in Coconut source)
from prelude.Options.Applicative import strArgument  #14 (line in Coconut source)
from prelude.Options.Applicative import subparser  #14 (line in Coconut source)
from prelude.Options.Applicative import hsubparser  #14 (line in Coconut source)
from prelude.Options.Applicative import abortOption  #14 (line in Coconut source)
from prelude.Options.Applicative import parserOptionGroup  #14 (line in Coconut source)
from prelude.Options.Applicative import progDesc  #14 (line in Coconut source)
from prelude.Options.Applicative import headerDoc  #14 (line in Coconut source)
from prelude.Options.Applicative import noIntersperse  #14 (line in Coconut source)
from prelude.Options.Applicative import forwardOptions  #14 (line in Coconut source)
from prelude.Options.Applicative import allPositional  #14 (line in Coconut source)
from prelude.Options.Applicative import info  #14 (line in Coconut source)
from prelude.Options.Applicative import multiSuffix  #14 (line in Coconut source)
from prelude.Options.Applicative import disambiguate  #14 (line in Coconut source)
from prelude.Options.Applicative import noBacktrack  #14 (line in Coconut source)
from prelude.Options.Applicative import subparserInline  #14 (line in Coconut source)
from prelude.Options.Applicative import columns  #14 (line in Coconut source)
from prelude.Options.Applicative import helpLongEquals  #14 (line in Coconut source)
from prelude.Options.Applicative import helpShowGlobals  #14 (line in Coconut source)
from prelude.Options.Applicative import helpIndent  #14 (line in Coconut source)
from prelude.Options.Applicative import briefHangPoint  #14 (line in Coconut source)
from prelude.Options.Applicative import prefs  #14 (line in Coconut source)
from prelude.Options.Applicative import defaultPrefs  #14 (line in Coconut source)
from prelude.Options.Applicative import helper  #14 (line in Coconut source)
from prelude.Options.Applicative import parserFailure  #14 (line in Coconut source)
from prelude.Options.Applicative import renderFailure  #14 (line in Coconut source)
from prelude.Options.Applicative import execParserPure  #14 (line in Coconut source)
from prelude.Options.Applicative import many  #14 (line in Coconut source)
from prelude.Options.Applicative import some  #14 (line in Coconut source)
from prelude.Options.Applicative import optional  #14 (line in Coconut source)
from prelude.Options.Applicative.BashCompletion import bashCompletionScript  #75 (line in Coconut source)
from prelude.Options.Applicative.BashCompletion import fishCompletionScript  #75 (line in Coconut source)
from prelude.Options.Applicative.BashCompletion import zshCompletionScript  #75 (line in Coconut source)
from prelude.Options.Applicative.Builder.Completer import requote  #80 (line in Coconut source)
from prelude.Options.Applicative.Help import annotate  #81 (line in Coconut source)
from prelude.Options.Applicative.Help import bold  #81 (line in Coconut source)
from prelude.Options.Applicative.Help import pretty  #81 (line in Coconut source)
from prelude.Options.Applicative.Help import stringChunk  #81 (line in Coconut source)
from prelude.Options.Applicative.Help import vsep  #81 (line in Coconut source)
from prelude.Options.Applicative.Help import chunked  #81 (line in Coconut source)
from prelude.Options.Applicative.Help import isEmpty  #81 (line in Coconut source)
from prelude.Options.Applicative.Help import noChunk  #81 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import briefDesc  #91 (line in Coconut source)
from prelude.Options.Applicative.Help.Core import footerHelp  #91 (line in Coconut source)
from prelude.Options.Applicative.Help.Chunk import extractChunk  #92 (line in Coconut source)
from prelude.Options.Applicative.Help.Levenshtein import editDistance  #93 (line in Coconut source)
from prelude.Options.Applicative.NonEmpty import some1  #94 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #95 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def run(  #98 (line in Coconut source)
    parser_info: T.Any,  #99 (line in Coconut source)
    args: _coconut.typing.Iterable[str],  #100 (line in Coconut source)
    parser_prefs: ParserPrefs=defaultPrefs  #101 (line in Coconut source)
    ) -> T.Any:  #102 (line in Coconut source)
    """The result, or the text of the failure."""  #103 (line in Coconut source)
    _coconut_case_match_to_0 = execParserPure(parser_prefs, parser_info, args)  #104 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #105 (line in Coconut source)
    if TYPE_CHECKING:  #105 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #105 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #105 (line in Coconut source)
        x = _coconut.unmatched  #105 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #105 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Success, 'Success', 1)  # type: _coconut_matched_fields  #105 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #105 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #105 (line in Coconut source)
            _coconut_case_match_check_0 = True  #105 (line in Coconut source)
    if _coconut_case_match_check_0:  #105 (line in Coconut source)
        x = _coconut_match_set_name_x  #105 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #105 (line in Coconut source)
        return x  #106 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #107 (line in Coconut source)
        if TYPE_CHECKING:  #107 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #107 (line in Coconut source)
            _coconut_match_set_name_failure = _coconut.unmatched  #107 (line in Coconut source)
            failure = _coconut.unmatched  #107 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Failure if TYPE_CHECKING or _coconut_type(Failure) is _coconut_type else _coconut_checkable(Failure)):  #107 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #107 (line in Coconut source)
                _coconut_match_set_name_failure = _coconut_match_temp_1[0]  #107 (line in Coconut source)
                _coconut_case_match_check_0 = True  #107 (line in Coconut source)
        if _coconut_case_match_check_0:  #107 (line in Coconut source)
            failure = _coconut_match_set_name_failure  #107 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #107 (line in Coconut source)
            return renderFailure(failure, "prog")[0]  #108 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #109 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #109 (line in Coconut source)
            _coconut_match_set_name_completion = _coconut.unmatched  #109 (line in Coconut source)
            completion = _coconut.unmatched  #109 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, CompletionInvoked if TYPE_CHECKING or _coconut_type(CompletionInvoked) is _coconut_type else _coconut_checkable(CompletionInvoked)):  #109 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, CompletionInvoked, 'CompletionInvoked', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #109 (line in Coconut source)
                _coconut_match_set_name_completion = _coconut_match_temp_2[0]  #109 (line in Coconut source)
                _coconut_case_match_check_0 = True  #109 (line in Coconut source)
        if _coconut_case_match_check_0:  #109 (line in Coconut source)
            completion = _coconut_match_set_name_completion  #109 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #109 (line in Coconut source)
            return _coconut_tail_call_of(unIO(completion.execCompletion("prog")).splitlines)()  #110 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #104 (line in Coconut source)
        if TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #104 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Success, 1)[0] or Success) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Failure, 1)[0] or Failure) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(CompletionInvoked, 1)[0] or CompletionInvoked):  #104 (line in Coconut source)
                _coconut.match_already_handled()  #104 (line in Coconut source)
            else:  #104 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #104 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #98 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def number(name: str, text: str) -> T.Any:  #113 (line in Coconut source)
    return _coconut_tail_call_of(option)(  #113 (line in Coconut source)
        auto, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long(name), metavar("INT")), help(text)))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(number)  #113 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def commands(*names: str) -> T.Any:  #118 (line in Coconut source)
    return _coconut_tail_call_of(subparser)(  #118 (line in Coconut source)
        mconcat([command(name, info(pure(name))) for name in names]))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commands)  #118 (line in Coconut source)


add = info(  #123 (line in Coconut source)
    liftA2(  #124 (line in Coconut source)
        lambda name, force: (name, force),  #125 (line in Coconut source)
        strArgument(metavar("NAME")),  #126 (line in Coconut source)
        switch((_coconut_op_U3c_U3e)(long("force"), help("Overwrite it")))),  #127 (line in Coconut source)
    progDesc("Add a thing"))  #129 (line in Coconut source)
cli = info((_coconut_op_U3c_U2a_U2a_U3e)(  #131 (line in Coconut source)
    liftA2(  #132 (line in Coconut source)
        lambda cmd, verbose: (cmd, verbose),  #133 (line in Coconut source)
        hsubparser((_coconut_op_U3c_U3e)(  #134 (line in Coconut source)
            command("add", add),  #135 (line in Coconut source)
            command("remove", info(strArgument(), progDesc("Remove a thing"))))),  #136 (line in Coconut source)
        switch((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("verbose"), short("v")), help("Say more")))),  #138 (line in Coconut source)
    helper))  #140 (line in Coconut source)


def test_help_is_wrapped() -> None:  #144 (line in Coconut source)
    described = option(auto, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("size"), short("s")), metavar("A_LONG_METAVARIABLE")), value(0)), help(  #145 (line in Coconut source)
        "This is a long description of an option, which   goes on for a few lines")))  #146 (line in Coconut source)
    text = run(  #148 (line in Coconut source)
        info((_coconut_op_U3c_U2a_U2a_U3e)(described, helper), progDesc("Also wrapped, " * 5)),  #149 (line in Coconut source)
        ["-h",],  #150 (line in Coconut source)
        prefs(columns(50)))  #151 (line in Coconut source)
    assert text == """\
Usage: prog [-s|--size A_LONG_METAVARIABLE]

  Also wrapped, Also wrapped, Also wrapped, Also
  wrapped, Also wrapped,

Available options:
  -s,--size A_LONG_METAVARIABLE
                           This is a long
                           description of an
                           option, which goes on
                           for a few lines
  -h,--help                Show this help text""", TYPE_CHECKING or _coconut_assert_msg('text == """\\\nUsage: prog [-s|--size A_LONG_METAVARIABLE]\n\n  Also wrapped, Also wrapped, Also wrapped, Also\n  wrapped, Also wrapped,\n\nAvailable options:\n  -s,--size A_LONG_METAVARIABLE\n                           This is a long\n                           description of an\n                           option, which goes on\n                           for a few lines\n  -h,--help                Show this help text"""', 'text', text)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_help_is_wrapped)  #144 (line in Coconut source)


def test_long_usage_hangs() -> None:  #168 (line in Coconut source)
    flags = reduce(  #169 (line in Coconut source)
        _coconut_lambda_partial(liftA2, lambda x, y: (x, y)),  #170 (line in Coconut source)
        [switch(long(name)) for name in ("first", "second", "third", "fourth")])  #171 (line in Coconut source)
    long_name = info(hsubparser(command("a-command-with-a-long-name", info(flags))))  #173 (line in Coconut source)
    assert run(long_name, ["a-command-with-a-long-name", "-h"], prefs(columns(40))).splitlines()[:4] == [  #174 (line in Coconut source)
        "Usage: prog a-command-with-a-long-name",  #175 (line in Coconut source)
        "         [--first] [--second] [--third]",  #176 (line in Coconut source)
        "         [--fourth]",  #177 (line in Coconut source)
        ""]  #178 (line in Coconut source)
    aligned = run(info((_coconut_op_U3c_U2a_U2a_U3e)(flags, helper)), ["-h",], prefs(columns(40))).splitlines()[:2]  #180 (line in Coconut source)
    assert aligned == [  #181 (line in Coconut source)
        "Usage: prog [--first] [--second]", "            [--third] [--fourth]"]  #182 (line in Coconut source)
    hung = run(  #184 (line in Coconut source)
        info((_coconut_op_U3c_U2a_U2a_U3e)(flags, helper)), ["-h",], prefs((_coconut_op_U3c_U3e)(columns(40), briefHangPoint(5)))  #185 (line in Coconut source)
        ).splitlines()[:2]  #186 (line in Coconut source)
    assert hung == ["Usage: prog", "         [--first] [--second] [--third]"]  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_usage_hangs)  #168 (line in Coconut source)


def test_groups() -> None:  #190 (line in Coconut source)
    inner = parserOptionGroup("Inner", number("inside", "Inside"))  #191 (line in Coconut source)
    outer = parserOptionGroup(  #192 (line in Coconut source)
        "Outer", liftA2(lambda x, y: (x, y), number("outside", "Outside"), inner))  #193 (line in Coconut source)
    more = parserOptionGroup("Outer", number("more", "More"))  #195 (line in Coconut source)
    p = liftA3(lambda x, y, z: (x, y, z), number("main", "Main"), outer, more)  #196 (line in Coconut source)
    assert run(info(p), ["--main=1", "--outside=2", "--inside=3", "--more=4"]) == (  #197 (line in Coconut source)
        1, (2, 3), 4)  #198 (line in Coconut source)
    assert run(info((_coconut_op_U3c_U2a_U2a_U3e)(p, helper)), ["-h",]).split("\n\n", 1)[1] == """\
Available options:
  --main INT                 Main
  -h,--help                  Show this help text

Outer
  --outside INT              Outside
  --more INT                 More

- Inner
    --inside INT             Inside"""  #210 (line in Coconut source)
    nested = parserOptionGroup("A", parserOptionGroup("B", number("x", "X")))  #211 (line in Coconut source)
    assert "\n\nA\n- B\n    --x INT                  X\n\nAvailable options:" in run(  #212 (line in Coconut source)
        info((_coconut_op_U3c_U2a_U2a_U3e)(nested, helper)), ["-h",])  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_groups)  #190 (line in Coconut source)


def test_command_groups() -> None:  #217 (line in Coconut source)
    p = (_coconut_op_U3c_U7c_U3e)(subparser(command("one", info(pure(1), progDesc("First")))), subparser((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #218 (line in Coconut source)
        command("two", info(pure(2), progDesc("Second"))),  #219 (line in Coconut source)
        commandGroup("Other commands:")),  #220 (line in Coconut source)
        hidden)))  #221 (line in Coconut source)
    assert run(info(p), ["two",]) == 2  #223 (line in Coconut source)
    assert run(info((_coconut_op_U3c_U2a_U2a_U3e)(p, helper)), ["-h",]) == """\
Usage: prog COMMAND

Available options:
  -h,--help                Show this help text

Available commands:
  one                      First

Other commands:
  two                      Second"""  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_command_groups)  #217 (line in Coconut source)


@pytest.mark.parametrize(  #237 (line in Coconut source)
    "p, usage", [  #238 (line in Coconut source)
        (some(strOption((_coconut_op_U3c_U3e)(short("x"), metavar("X")))), "(-x X)..."),  #240 (line in Coconut source)
        (many(strOption((_coconut_op_U3c_U3e)(short("x"), metavar("X")))), "[-x X]..."),  #241 (line in Coconut source)
        (some(strArgument(metavar("X"))), "X..."), (  #242 (line in Coconut source)
            many(  #244 (line in Coconut source)
                liftA2(  #245 (line in Coconut source)
                    lambda x, y: (x, y),  #246 (line in Coconut source)
                    strArgument(metavar("X")),  #247 (line in Coconut source)
                    strArgument(metavar("Y")))),  #248 (line in Coconut source)
            "[X Y]..."),  #251 (line in Coconut source)
        (some(flag_(1, (_coconut_op_U3c_U3e)(short("a"), short("b")))), "(-a|-b)..."),  #253 (line in Coconut source)
        (some1(flag_(1, short("a"))), "(-a)..."), (  #254 (line in Coconut source)
            optional((_coconut_op_U3c_U7c_U3e)(flag_(1, (_coconut_op_U3c_U3e)(short("a"), long("aa"))), flag_(2, short("b")))),  #256 (line in Coconut source)
            "[(-a|--aa) | -b]"), (  #257 (line in Coconut source)
            optional(  #260 (line in Coconut source)
                liftA2(  #261 (line in Coconut source)
                    lambda x, y: (x, y),  #262 (line in Coconut source)
                    flag_(1, short("a")),  #263 (line in Coconut source)
                    optional(flag_(2, short("b"))))),  #264 (line in Coconut source)
            "[-a [-b]]"),  #267 (line in Coconut source)
        (switch((_coconut_op_U3c_U3e)(long("shown"), style(_coconut_partial(annotate, bold)))), "[\x1b[0;1m--shown\x1b[0m]"),  #269 (line in Coconut source)
        (switch((_coconut_op_U3c_U3e)(long("shown"), style(const(pretty("anything"))))), "[anything]")])  #270 (line in Coconut source)
@_coconut_lazy_annotated  #273 (line in Coconut source)
def test_usage(p: T.Any, usage: str) -> None:  #273 (line in Coconut source)
    from prelude.Options.Applicative.Help import prettyString  #274 (line in Coconut source)
    assert (  #275 (line in Coconut source)
        prettyString(1.0, 80, extractChunk(briefDesc(prefs(multiSuffix("...")), p)))  #276 (line in Coconut source)
        == usage)  #277 (line in Coconut source)



def test_help_preferences() -> None:  #281 (line in Coconut source)
    p = (_coconut_op_U3c_U2a_U2a_U3e)(option(auto, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("size"), short("s")), help("Size"))), helper)  #282 (line in Coconut source)
    assert run(info(p), ["-h",], prefs((_coconut_op_U3c_U3e)(helpLongEquals, helpIndent(16)))) == (  #283 (line in Coconut source)
        "Usage: prog (-s|--size=ARG)\n\nAvailable options:\n" +  #284 (line in Coconut source)
        "  -s,--size=ARG    Size\n  -h,--help        Show this help text")  #285 (line in Coconut source)
    assert "Global options:\n  -v,--verbose             Say more" in run(  #287 (line in Coconut source)
        cli, ["add", "-h"], prefs(helpShowGlobals))  #288 (line in Coconut source)
    assert "Global options:" not in run(cli, ["add", "-h"])  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_help_preferences)  #281 (line in Coconut source)


def test_docs() -> None:  #293 (line in Coconut source)
    doc = vsep(["One:", "  indented"])  #294 (line in Coconut source)
    assert "  -x                       One:\n                             indented" in run(  #295 (line in Coconut source)
        info((_coconut_op_U3c_U2a_U2a_U3e)(flag_(1, (_coconut_op_U3c_U3e)(short("x"), helpDoc(Just(doc)))), helper)), ["-h",])  #296 (line in Coconut source)
    assert run(info(helper, headerDoc(Just(annotate(bold, "Title")))), ["-h",]).startswith(  #298 (line in Coconut source)
        "\x1b[0;1mTitle\x1b[0m\n\nUsage:")  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_docs)  #293 (line in Coconut source)


def test_help_for_a_command() -> None:  #303 (line in Coconut source)
    assert run(cli, ["--help", "add"]) == run(cli, ["add", "--help"])  #304 (line in Coconut source)
    assert run(cli, ["--help", "nothing"]) == run(cli, ["--help",])  #305 (line in Coconut source)
    assert run(cli, ["add", "--help"]).startswith(  #306 (line in Coconut source)
        "Usage: prog add NAME [--force]\n\n  Add a thing\n\nAvailable options:")  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_help_for_a_command)  #303 (line in Coconut source)


def test_options_after_a_command() -> None:  #311 (line in Coconut source)
    assert run(cli, ["add", "x", "-v", "--force"]).startswith(  #312 (line in Coconut source)
        "Invalid option `--force'\n\nDid you mean this?")  #313 (line in Coconut source)
    assert run(cli, ["add", "x", "--force", "-v"]) == (("x", True), True)  #315 (line in Coconut source)
    assert run(cli, ["add", "x", "-v"], prefs(noBacktrack)).startswith(  #316 (line in Coconut source)
        "Invalid option `-v'")  #317 (line in Coconut source)
    assert run(cli, ["add", "-v", "--force", "x"], prefs(subparserInline)) == (  #319 (line in Coconut source)
        ("x", True), True)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options_after_a_command)  #311 (line in Coconut source)


def test_disambiguate() -> None:  #324 (line in Coconut source)
    p = info((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(  #325 (line in Coconut source)
        flag_(1, long("foo")),  #326 (line in Coconut source)
        flag_(2, long("bar"))),  #327 (line in Coconut source)
        flag_(3, long("barn"))),  #328 (line in Coconut source)
        commands("apple", "orange")))  #329 (line in Coconut source)
    assert (  #331 (line in Coconut source)
        [run(p, [arg,], prefs(disambiguate)) for arg in ["--f", "--bar", "--barn", "or"]]  #332 (line in Coconut source)
        == [1, 2, 3, "orange"])  #333 (line in Coconut source)
    assert run(p, ["--ba",], prefs(disambiguate)).startswith("Invalid option `--ba'")  #335 (line in Coconut source)
    assert run(p, ["--f",]).startswith("Invalid option `--f'")  #336 (line in Coconut source)
    # an abbreviation has to be of only one of the commands of every subparser
    fruit = info((_coconut_op_U3c_U7c_U3e)(commands("orangutan"), commands("orange", "apple")))  #338 (line in Coconut source)
    assert run(fruit, ["orang",], prefs(disambiguate)).startswith(  #339 (line in Coconut source)
        "Invalid argument `orang'")  #340 (line in Coconut source)
    assert run(fruit, ["a",], prefs(disambiguate)) == "apple"  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_disambiguate)  #324 (line in Coconut source)


def test_policies() -> None:  #345 (line in Coconut source)
    p = liftA2(lambda foo, args: (foo, args), switch(long("foo")), many(strArgument()))  #346 (line in Coconut source)
    args = ["--foo", "x", "--fo", "y"]  #347 (line in Coconut source)
    assert run(info(p), args).startswith("Invalid option `--fo'")  #348 (line in Coconut source)
    assert run(info(p, noIntersperse), args) == (True, ["x", "--fo", "y"])  #349 (line in Coconut source)
    assert run(info(p, forwardOptions), ["x", "--fo", "--foo", "y"]) == (  #350 (line in Coconut source)
        True, ["x", "--fo", "y"])  #351 (line in Coconut source)
    assert run(info(p, allPositional), args) == (False, args)  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_policies)  #345 (line in Coconut source)


def test_many_fills_in_whole_copies() -> None:  #356 (line in Coconut source)
    p = info(  #357 (line in Coconut source)
        many(liftA2(lambda a, x: (a, x), optional(strOption(short("a"))), strArgument())))  #358 (line in Coconut source)
    assert run(p, ["foo", "-abar", "baz"]) == [(Just("bar"), "foo"), (nothing, "baz")]  #360 (line in Coconut source)
    assert len(run(p, ["foo",] * 4000)) == 4000  #361 (line in Coconut source)
    assert run(info(some1(strArgument())), ["x", "y"]) == NonEmpty("x", ["y",])  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_fills_in_whole_copies)  #356 (line in Coconut source)


def test_suggestions() -> None:  #365 (line in Coconut source)
    assert run(info(commands("first", "fst", "far-off")), ["fist",]).startswith(  #366 (line in Coconut source)
        "Invalid argument `fist'\n\nDid you mean one of these?\n    first\n    fst\n\nUsage:")  #367 (line in Coconut source)
    assert "Did you mean" not in run(info(commands("first")), ["something",])  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_suggestions)  #365 (line in Coconut source)


@pytest.mark.parametrize(  #372 (line in Coconut source)
    "a, b, distance", [  #373 (line in Coconut source)
        ("", "", 0),  #375 (line in Coconut source)
        ("", "abc", 3),  #376 (line in Coconut source)
        ("abc", "abc", 0),  #377 (line in Coconut source)
        ("abcd", "acbd", 1),  #378 (line in Coconut source)
        ("kitten", "sitting", 3)])  #379 (line in Coconut source)
@_coconut_lazy_annotated  #382 (line in Coconut source)
def test_edit_distance(a: str, b: str, distance: int) -> None:  #382 (line in Coconut source)
    assert editDistance(a, b) == editDistance(b, a) == distance  #383 (line in Coconut source)



def test_errors() -> None:  #386 (line in Coconut source)
    aborting = info((ap_flipped)(abortOption(ErrorMsg("no!"), long("abort")), pure(1)))  #387 (line in Coconut source)
    assert run(aborting, ["--abort",]).startswith("no!\n\nUsage: prog [--abort]")  #388 (line in Coconut source)
    assert (  #389 (line in Coconut source)
        run(info(strOption((_coconut_op_U3c_U3e)(long("x"), noArgError(InfoMsg("needs one"))))), ["--x",])  #390 (line in Coconut source)
        == "needs one")  #391 (line in Coconut source)
    checked = argument(  #393 (line in Coconut source)
        (_coconut_op_U3c_U7c_U3e)(((bind)(auto, (lambda x: pure(x) if x == 42 else mempty_reader))),  #394 (line in Coconut source)
        readerError("not 42")))  #395 (line in Coconut source)
    assert run(info(checked), ["3",]).startswith("not 42")  #397 (line in Coconut source)
    assert run(info(checked), ["42",]) == 42  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #386 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def ap_flipped(f: T.Any, x: T.Any) -> T.Any:  #401 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U3c_U2a_U2a_U3e))(x, f)  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ap_flipped)  #401 (line in Coconut source)


mempty_reader: T.Any = readerError("wrong")  #404 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #404 (line in Coconut source)


def test_results() -> None:  #407 (line in Coconut source)
    result = execParserPure(defaultPrefs, cli, ["nope",])  #408 (line in Coconut source)
    noted = overFailure(lambda h: (_coconut_op_U3c_U3e)(h, footerHelp(stringChunk("See the manual."))), result)  #409 (line in Coconut source)
    assert (isinstance)(noted, Failure)  #410 (line in Coconut source)
    assert renderFailure(noted.failure, "prog")[0].endswith(  #411 (line in Coconut source)
        "COMMAND [-v|--verbose]\n\nSee the manual.")  #412 (line in Coconut source)
    asked = parserFailure(defaultPrefs, cli, ShowHelpText(nothing), [])  #414 (line in Coconut source)
    assert renderFailure(asked, "prog") == (run(cli, ["-h",]), ExitSuccess())  #415 (line in Coconut source)
    assert renderFailure(fmap(ident, asked), "prog") == renderFailure(asked, "prog")  #416 (line in Coconut source)
    assert (  #417 (line in Coconut source)
        fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Success(1))  #418 (line in Coconut source)
        == Success(2)  #419 (line in Coconut source)
        == ((bind)(Success(1), (lambda x: Success(x + 1)))))  #420 (line in Coconut source)
    assert ((bind)(result, Success)) == result  #422 (line in Coconut source)
    assert run(fmap(_coconut.operator.itemgetter((0)), add), ["x",]) == "x"  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_results)  #407 (line in Coconut source)


def test_chunks() -> None:  #426 (line in Coconut source)
    assert chunked((_coconut.operator.add), stringChunk("a"), noChunk) == stringChunk("a")  #427 (line in Coconut source)
    assert isEmpty(stringChunk("")) and not isEmpty(stringChunk("x"))  #428 (line in Coconut source)
    assert ((_coconut_op_U3c_U7c_U3e)(stringChunk("a"), stringChunk("b"))) == stringChunk("a")  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chunks)  #426 (line in Coconut source)


@_coconut_tco  #432 (line in Coconut source)
def complete(parser_info: T.Any, words: T.List[str], *options: str) -> T.Any:  #432 (line in Coconut source)
    _coconut_where_word_args_0 = [f"--bash-completion-word={word}" for word in ["prog", *words]]  #436 (line in Coconut source)


    return _coconut_tail_call_of(run)(  #433 (line in Coconut source)
        parser_info, [*options, f"--bash-completion-index={len(words)}", *_coconut_where_word_args_0])  #434 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(complete)  #432 (line in Coconut source)


def test_completion() -> None:  #439 (line in Coconut source)
    assert complete(cli, ["",]) == ["add", "remove", "--verbose", "-v", "--help", "-h"]  #440 (line in Coconut source)
    assert complete(cli, ["--v",]) == ["--verbose",]  #441 (line in Coconut source)
    assert complete(cli, ["add", "x", "--"]) == ["--force", "--help"]  #442 (line in Coconut source)
    p = info(liftA2(lambda x, y: (x, y), strOption((_coconut_op_U3c_U3e)(long("color"), completeWith(["red", "green"]))), many(  #443 (line in Coconut source)
        strArgument((_coconut_op_U3c_U3e)(  #444 (line in Coconut source)
            completer(mkCompleter(lambda word: pure_io([word + "!",]))),  #445 (line in Coconut source)
            completeWith(["file",]))))))  #446 (line in Coconut source)
    assert complete(p, ["--color", ""]) == ["red", "green"]  #449 (line in Coconut source)
    assert complete(p, ["--color", "g"]) == ["green",]  #450 (line in Coconut source)
    assert complete(p, ["x", "f"]) == ["f!", "file"]  #451 (line in Coconut source)
    assert complete(p, ["--", ""]) == ["!", "file"]  #452 (line in Coconut source)
    # only the next positional argument is completed
    two = info(  #454 (line in Coconut source)
        liftA2(  #455 (line in Coconut source)
            lambda x, y: (x, y),  #456 (line in Coconut source)
            strArgument(completeWith(["one",])),  #457 (line in Coconut source)
            strArgument(completeWith(["two",]))))  #458 (line in Coconut source)
    assert (complete(two, ["",]), complete(two, ["one", ""])) == (["one",], ["two",])  #461 (line in Coconut source)
    assert complete(two, ["one", "two", "three", ""]) == []  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_completion)  #439 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def pure_io(x: T.Any) -> T.Any:  #465 (line in Coconut source)
    from prelude import IO  #466 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: x)  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pure_io)  #465 (line in Coconut source)


def test_completion_descriptions() -> None:  #470 (line in Coconut source)
    assert complete(cli, ["",], "--bash-completion-enriched")[:3] == [  #471 (line in Coconut source)
        "add\tAdd a thing", "remove\tRemove a thing", "--verbose\tSay more"]  #472 (line in Coconut source)
    assert complete(cli, ["--v",], "--bash-completion-enriched", "--bash-completion-option-desc-length=3") == [  #474 (line in Coconut source)
        "--verbose\tSay...",]  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_completion_descriptions)  #470 (line in Coconut source)


def test_completers() -> None:  #479 (line in Coconut source)
    ref = listIOCompleter(pure_io(["abc", "abd", "x"]))  #480 (line in Coconut source)
    assert unIO(ref.runCompleter("ab")) == ["abc", "abd"]  #481 (line in Coconut source)
    assert unIO(((_coconut_op_U3c_U3e)(ref, ref)).runCompleter("x")) == ["x", "x"]  #482 (line in Coconut source)
    assert [requote(word) for word in ["a b", "'a b", '"a\\$b', "a\\ b", "it's"]] == [  #483 (line in Coconut source)
        "'a b'", "'a b'", "'a$b'", "'a b'", """'it'"'"'s'"""]  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_completers)  #479 (line in Coconut source)


@pytest.mark.skipif(sys.platform == "win32", reason="needs bash")  #488 (line in Coconut source)
@_coconut_lazy_annotated  #489 (line in Coconut source)
def test_bash_script(tmp_path: Path) -> None:  #489 (line in Coconut source)
    # a program that shows what it's asked, with the real script around it
    prog = tmp_path / "a prog"  #491 (line in Coconut source)
    prog.write_text("#!/bin/bash\nprintf '%s\\n' \"$*\" 'two words'\n")  #492 (line in Coconut source)
    prog.chmod(0o755)  #493 (line in Coconut source)
    script = bashCompletionScript(str(prog), "prog") + (  #494 (line in Coconut source)
        'COMP_WORDS=(prog "a b" c); COMP_CWORD=2; _prog; printf "%s;" "${COMPREPLY[@]}"')  #495 (line in Coconut source)
    done = subprocess.run(  #497 (line in Coconut source)
        ["bash", "-c", script], capture_output=True, text=True, check=True)  #498 (line in Coconut source)
    assert done.stdout == (  #500 (line in Coconut source)
        "--bash-completion-index 2 --bash-completion-word prog --bash-completion-word a b --bash-completion-word c;two words;")  #501 (line in Coconut source)



def test_scripts() -> None:  #505 (line in Coconut source)
    assert (  #506 (line in Coconut source)
        run(cli, ["--bash-completion-script", "/bin/prog"])  #507 (line in Coconut source)
        == bashCompletionScript("/bin/prog", "prog").splitlines())  #508 (line in Coconut source)
    assert (  #510 (line in Coconut source)
        run(cli, ["--zsh-completion-script", "/bin/prog"])  #511 (line in Coconut source)
        == zshCompletionScript("/bin/prog", "prog").splitlines())  #512 (line in Coconut source)
    assert "for completion in (/bin/prog $request)" in fishCompletionScript(  #514 (line in Coconut source)
        "/bin/prog", "prog")  #515 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scripts)  #505 (line in Coconut source)
