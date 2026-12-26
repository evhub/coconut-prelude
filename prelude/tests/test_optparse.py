#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe7cd633c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_optparse.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Options.Applicative (optparse-applicative)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



import pytest  #3 (line in Coconut source)

from prelude.base.classes import fmap  #5 (line in Coconut source)
from prelude.base.classes import pure  #5 (line in Coconut source)
from prelude.base.classes import bind  #5 (line in Coconut source)
from prelude.base.classes import liftA2  #5 (line in Coconut source)
from prelude.base.classes import liftA3  #5 (line in Coconut source)
from prelude.base.classes import alt  #5 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #6 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a_U2a_U3e  #6 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #9 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #9 (line in Coconut source)
from prelude.Options.Applicative import ReadM  #10 (line in Coconut source)
from prelude.Options.Applicative import str_  #10 (line in Coconut source)
from prelude.Options.Applicative import auto  #10 (line in Coconut source)
from prelude.Options.Applicative import eitherReader  #10 (line in Coconut source)
from prelude.Options.Applicative import maybeReader  #10 (line in Coconut source)
from prelude.Options.Applicative import readerError  #10 (line in Coconut source)
from prelude.Options.Applicative import long  #10 (line in Coconut source)
from prelude.Options.Applicative import short  #10 (line in Coconut source)
from prelude.Options.Applicative import metavar  #10 (line in Coconut source)
from prelude.Options.Applicative import help  #10 (line in Coconut source)
from prelude.Options.Applicative import value  #10 (line in Coconut source)
from prelude.Options.Applicative import showDefault  #10 (line in Coconut source)
from prelude.Options.Applicative import showDefaultWith  #10 (line in Coconut source)
from prelude.Options.Applicative import hidden  #10 (line in Coconut source)
from prelude.Options.Applicative import internal  #10 (line in Coconut source)
from prelude.Options.Applicative import command  #10 (line in Coconut source)
from prelude.Options.Applicative import progDesc  #10 (line in Coconut source)
from prelude.Options.Applicative import header  #10 (line in Coconut source)
from prelude.Options.Applicative import footer  #10 (line in Coconut source)
from prelude.Options.Applicative import failureCode  #10 (line in Coconut source)
from prelude.Options.Applicative import briefDesc  #10 (line in Coconut source)
from prelude.Options.Applicative import showHelpOnError  #10 (line in Coconut source)
from prelude.Options.Applicative import showHelpOnEmpty  #10 (line in Coconut source)
from prelude.Options.Applicative import option  #10 (line in Coconut source)
from prelude.Options.Applicative import strOption  #10 (line in Coconut source)
from prelude.Options.Applicative import flag  #10 (line in Coconut source)
from prelude.Options.Applicative import flag_  #10 (line in Coconut source)
from prelude.Options.Applicative import switch  #10 (line in Coconut source)
from prelude.Options.Applicative import argument  #10 (line in Coconut source)
from prelude.Options.Applicative import strArgument  #10 (line in Coconut source)
from prelude.Options.Applicative import subparser  #10 (line in Coconut source)
from prelude.Options.Applicative import hsubparser  #10 (line in Coconut source)
from prelude.Options.Applicative import simpleVersioner  #10 (line in Coconut source)
from prelude.Options.Applicative import helper  #10 (line in Coconut source)
from prelude.Options.Applicative import info  #10 (line in Coconut source)
from prelude.Options.Applicative import prefs  #10 (line in Coconut source)
from prelude.Options.Applicative import defaultPrefs  #10 (line in Coconut source)
from prelude.Options.Applicative import Success  #10 (line in Coconut source)
from prelude.Options.Applicative import Failure  #10 (line in Coconut source)
from prelude.Options.Applicative import getParseResult  #10 (line in Coconut source)
from prelude.Options.Applicative import execParserPure  #10 (line in Coconut source)
from prelude.Options.Applicative import renderFailure  #10 (line in Coconut source)
from prelude.Options.Applicative import handleParseResult  #10 (line in Coconut source)
from prelude.Options.Applicative import many  #10 (line in Coconut source)
from prelude.Options.Applicative import some  #10 (line in Coconut source)
from prelude.Options.Applicative import optional  #10 (line in Coconut source)
from .helpers import raised  #58 (line in Coconut source)


greet = liftA3(  #61 (line in Coconut source)
    lambda name, times, loud: (name, times, loud),  #62 (line in Coconut source)
    strOption((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("name"), short("n")), metavar("NAME")), help("Who to greet"))),  #63 (line in Coconut source)
    option(  #64 (line in Coconut source)
        auto, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #65 (line in Coconut source)
        long("count"), short("c")), metavar("INT")), value(  #66 (line in Coconut source)
            1)),  #67 (line in Coconut source)
        showDefault), help("How many times"))),  #68 (line in Coconut source)
    switch((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("loud"), short("l")), help("Shout"))))  #70 (line in Coconut source)
greet_info = info((_coconut_op_U3c_U2a_U2a_U3e)(  #72 (line in Coconut source)
    greet, helper), (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #73 (line in Coconut source)
    progDesc("Greet someone"), header("greet - a greeter")), footer("Have fun")))  #74 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def run(parser_info, args, parser_prefs=defaultPrefs):  #78 (line in Coconut source)
    return _coconut_tail_call_of(execParserPure)(  #78 (line in Coconut source)
        parser_prefs, parser_info, args)  #79 (line in Coconut source)



@_coconut_tco  #83 (line in Coconut source)
def rendered(parser_info, args, parser_prefs=defaultPrefs):  #83 (line in Coconut source)
    result = run(parser_info, args, parser_prefs)  #84 (line in Coconut source)
    assert (isinstance)(result, Failure), result  #85 (line in Coconut source)
    return _coconut_tail_call_of(renderFailure)(result.failure, "greet")  #86 (line in Coconut source)



@pytest.mark.parametrize(  #89 (line in Coconut source)
    "args, expected", [  #90 (line in Coconut source)
        (["--name", "bob"], ("bob", 1, False)),  #92 (line in Coconut source)
        (["--name=bob", "--count", "3", "--loud"], ("bob", 3, True)),  #93 (line in Coconut source)
        (["-n", "bob", "-c3", "-l"], ("bob", 3, True)),  #94 (line in Coconut source)
        (["-lnbob",], ("bob", 1, True)),  #95 (line in Coconut source)
        (["-c", "2", "-n", "x"], ("x", 2, False)),  #96 (line in Coconut source)
        (["--count=-5", "-n", "x"], ("x", -5, False))])  #97 (line in Coconut source)
def test_options(args, expected):  #100 (line in Coconut source)
    assert run(greet_info, args) == Success(expected)  #101 (line in Coconut source)



def test_errors():  #104 (line in Coconut source)
    usage = (  #105 (line in Coconut source)
        "Usage: greet (-n|--name NAME) [-c|--count INT] [-l|--loud]\n\n  Greet someone")  #106 (line in Coconut source)
    assert rendered(greet_info, []) == (  #108 (line in Coconut source)
        "Missing: (-n|--name NAME)\n\n" + usage, ExitFailure(1))  #109 (line in Coconut source)
    assert rendered(greet_info, ["-n",]) == (  #111 (line in Coconut source)
        "The option `-n` expects an argument.\n\n" + usage, ExitFailure(1))  #112 (line in Coconut source)
    assert rendered(greet_info, ["-n", "a", "-c", "x"]) == (  #114 (line in Coconut source)
        "option -c: cannot parse value `x'\n\n" + usage, ExitFailure(1))  #115 (line in Coconut source)
    assert rendered(greet_info, ["--missing",]) == (  #117 (line in Coconut source)
        "Invalid option `--missing'\n\n" + usage, ExitFailure(1))  #118 (line in Coconut source)
    assert rendered(greet_info, ["-n", "a", "extra"]) == (  #120 (line in Coconut source)
        "Invalid argument `extra'\n\n" + usage, ExitFailure(1))  #121 (line in Coconut source)
    assert rendered(greet_info, ["--loud=yes",])[0].startswith(  #123 (line in Coconut source)
        "Invalid option `--loud=yes'\n\nDid you mean this?\n    --loud\n\nUsage:")  #124 (line in Coconut source)
    assert rendered(info(greet, failureCode(3)), [])[1] == ExitFailure(3)  #126 (line in Coconut source)



def test_help():  #129 (line in Coconut source)
    text, code = rendered(greet_info, ["--help",])  #130 (line in Coconut source)
    assert code == ExitSuccess()  #131 (line in Coconut source)
    assert text == "\n".join([  #132 (line in Coconut source)
        "greet - a greeter",  #133 (line in Coconut source)
        "",  #134 (line in Coconut source)
        "Usage: greet (-n|--name NAME) [-c|--count INT] [-l|--loud]",  #135 (line in Coconut source)
        "",  #136 (line in Coconut source)
        "  Greet someone",  #137 (line in Coconut source)
        "",  #138 (line in Coconut source)
        "Available options:",  #139 (line in Coconut source)
        "  -n,--name NAME           Who to greet",  #140 (line in Coconut source)
        "  -c,--count INT           How many times (default: 1)",  #141 (line in Coconut source)
        "  -l,--loud                Shout",  #142 (line in Coconut source)
        "  -h,--help                Show this help text",  #143 (line in Coconut source)
        "",  #144 (line in Coconut source)
        "Have fun"])  #145 (line in Coconut source)
    assert rendered(greet_info, ["-n", "x", "-h"])[1] == ExitSuccess()  #147 (line in Coconut source)
    assert rendered(info((_coconut_op_U3c_U2a_U2a_U3e)(greet, helper), (_coconut_op_U3c_U3e)(briefDesc, progDesc("hidden"))), ["-h",])[0] == (  #148 (line in Coconut source)
        "Usage: greet (-n|--name NAME) [-c|--count INT] [-l|--loud]")  #149 (line in Coconut source)
    # showHelpOnError puts the help after the error, and showHelpOnEmpty shows it for no arguments
    assert rendered(greet_info, [], prefs(showHelpOnError))[0].startswith(  #152 (line in Coconut source)
        "Missing: (-n|--name NAME)\n\ngreet - a greeter\n\nUsage:")  #153 (line in Coconut source)
    assert rendered(greet_info, [], prefs(showHelpOnEmpty)) == (  #155 (line in Coconut source)
        rendered(greet_info, ["--help",])[0], ExitFailure(1))  #156 (line in Coconut source)



def test_arguments_and_many():  #160 (line in Coconut source)
    files = liftA2(  #161 (line in Coconut source)
        lambda n, fs: (n, fs),  #162 (line in Coconut source)
        argument(auto, metavar("N")),  #163 (line in Coconut source)
        many(strArgument(metavar("FILE"))))  #164 (line in Coconut source)
    assert run(info(files), ["3", "a", "-", "b"]) == Success((3, ["a", "-", "b"]))  #166 (line in Coconut source)
    assert run(info(files), ["3", "--", "-x", "--y"]) == Success((3, ["-x", "--y"]))  #167 (line in Coconut source)
    assert rendered(info(files), [])[0] == "Missing: N\n\nUsage: greet N [FILE]"  #168 (line in Coconut source)
    some_files = some(strArgument(metavar("FILE")))  #169 (line in Coconut source)
    assert run(info(some_files), ["a", "b"]) == Success(["a", "b"])  #170 (line in Coconut source)
    assert rendered(info(some_files), [])[0] == "Missing: FILE\n\nUsage: greet FILE"  #171 (line in Coconut source)
    includes = many(strOption((_coconut_op_U3c_U3e)(short("I"), metavar("DIR"))))  #172 (line in Coconut source)
    assert run(info(includes), ["-Ia", "-I", "b", "-I=c"]) == Success(["a", "b", "=c"])  #173 (line in Coconut source)
    assert run(info(includes), []) == Success([])  #174 (line in Coconut source)
    # many over a parser with more than one part fills in each copy before starting the next
    pairs = many(  #176 (line in Coconut source)
        liftA2(lambda k, v: (k, v), strOption(long("key")), strOption(long("val"))))  #177 (line in Coconut source)
    assert run(info(pairs), ["--key", "a", "--val", "1", "--val", "2", "--key", "b"]) == Success(  #179 (line in Coconut source)
        [("a", "1"), ("b", "2")])  #180 (line in Coconut source)
    assert getParseResult(run(info(pairs), ["--key", "a"])) == nothing  #182 (line in Coconut source)



def test_long_argument_lists():  #185 (line in Coconut source)
    args = [str(i) for i in range(5000)]  #186 (line in Coconut source)
    assert run(info(many(argument(auto))), args) == Success(list(range(5000)))  #187 (line in Coconut source)



def test_alternatives_and_optional():  #190 (line in Coconut source)
    mode = (  #191 (line in Coconut source)
        (alt)(  #194 (line in Coconut source)
        (alt)(  #193 (line in Coconut source)
        flag_("fast", long("fast")),  #192 (line in Coconut source)
        flag_("slow", long("slow"))),  #193 (line in Coconut source)
        pure("normal")))  #194 (line in Coconut source)
    assert [getParseResult(run(info(mode), args)) for args in [["--fast",], ["--slow",], []]] == [  #196 (line in Coconut source)
        Just("fast"),  #197 (line in Coconut source)
        Just("slow"),  #198 (line in Coconut source)
        Just("normal")]  #199 (line in Coconut source)
    # <|> commits to the side that was used
    assert rendered(info(mode), ["--fast", "--slow"])[0].startswith(  #202 (line in Coconut source)
        "Invalid option `--slow'")  #203 (line in Coconut source)
    either_one = (alt)(flag_(1, long("one")), flag_(2, long("two")))  #205 (line in Coconut source)
    assert (  #206 (line in Coconut source)
        rendered(info(either_one), [])[0]  #207 (line in Coconut source)
        == "Missing: (--one | --two)\n\nUsage: greet (--one | --two)")  #208 (line in Coconut source)
    level = flag(0, 1, long("verbose"))  #210 (line in Coconut source)
    assert [getParseResult(run(info(level), args)) for args in [[], ["--verbose",]]] == [  #211 (line in Coconut source)
        Just(0), Just(1)]  #212 (line in Coconut source)
    maybe_name = optional(strOption((_coconut_op_U3c_U3e)(long("name"), metavar("NAME"))))  #214 (line in Coconut source)
    assert [getParseResult(run(info(maybe_name), args)) for args in [[], ["--name", "x"]]] == [  #215 (line in Coconut source)
        Just(nothing), Just(Just("x"))]  #216 (line in Coconut source)
    assert (  #218 (line in Coconut source)
        rendered(info(maybe_name), ["-x",])[0]  #219 (line in Coconut source)
        == "Invalid option `-x'\n\nUsage: greet [--name NAME]")  #220 (line in Coconut source)



def test_readers():  #224 (line in Coconut source)
    positive = eitherReader(  #225 (line in Coconut source)
        lambda s: Right(int(s)) if s.isdigit() else Left(f"not a number: {s}"))  #226 (line in Coconut source)
    assert run(info(argument(positive)), ["12",]) == Success(12)  #228 (line in Coconut source)
    assert rendered(info(argument(positive)), ["x",])[0].startswith("not a number: x")  #229 (line in Coconut source)
    color = maybeReader(lambda s: Just(s.upper()) if s in ("red", "blue") else nothing)  #230 (line in Coconut source)
    assert run(info(option(color, long("color"))), ["--color", "red"]) == Success("RED")  #231 (line in Coconut source)
    assert rendered(info(option(color, long("color"))), ["--color", "pink"])[0].startswith(  #232 (line in Coconut source)
        "option --color: cannot parse value `pink'")  #233 (line in Coconut source)
    doubled = fmap(lambda x: x * 2, auto)  #235 (line in Coconut source)
    assert run(info(argument(doubled)), ["21",]) == Success(42)  #236 (line in Coconut source)
    checked = (bind)(auto, (lambda x: pure(x) if x > 0 else readerError("must be positive")))  #237 (line in Coconut source)
    assert run(info(argument(checked)), ["3",]) == Success(3)  #238 (line in Coconut source)
    assert rendered(info(argument(checked)), ["-3",])[0].startswith("Invalid option")  #239 (line in Coconut source)
    assert rendered(info(argument(checked)), ["--", "-3"])[0].startswith(  #240 (line in Coconut source)
        "must be positive")  #241 (line in Coconut source)
    assert run(info(argument(auto)), ['"quoted"',]) == Success("quoted")  #243 (line in Coconut source)
    assert run(info(argument(str_)), ['"quoted"',]) == Success('"quoted"')  #244 (line in Coconut source)
    assert ReadM.__pure__(1).run("anything") == Right(1)  #245 (line in Coconut source)



def test_defaults_and_visibility():  #248 (line in Coconut source)
    shown = option(  #249 (line in Coconut source)
        auto, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("size"), value(3)), showDefaultWith(lambda n: f"{n}px")), help("Size")))  #250 (line in Coconut source)
    secret = switch((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("secret"), hidden), help("Shh")))  #252 (line in Coconut source)
    gone = switch((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("gone"), internal), help("Gone")))  #253 (line in Coconut source)
    p = liftA3(lambda a, b, c: (a, b, c), shown, secret, gone)  #254 (line in Coconut source)
    text = rendered(info((_coconut_op_U3c_U2a_U2a_U3e)(p, helper)), ["--help",])[0]  #255 (line in Coconut source)
    assert text.splitlines()[0] == "Usage: greet [--size ARG]"  #256 (line in Coconut source)
    assert "  --size ARG               Size (default: 3px)" in text, TYPE_CHECKING or _coconut_assert_msg('"  --size ARG               Size (default: 3px)" in text', 'text', text)  #257 (line in Coconut source)
    assert "  --secret                 Shh" in text, TYPE_CHECKING or _coconut_assert_msg('"  --secret                 Shh" in text', 'text', text)  #258 (line in Coconut source)
    assert "gone" not in text, TYPE_CHECKING or _coconut_assert_msg('"gone" not in text', 'text', text)  #259 (line in Coconut source)
    assert run(info(p), ["--gone", "--secret"]) == Success((3, True, True))  #260 (line in Coconut source)



def test_subcommands():  #263 (line in Coconut source)
    add = info(  #264 (line in Coconut source)
        fmap(lambda name: ("add", name), strArgument(metavar("NAME"))),  #265 (line in Coconut source)
        progDesc("Add a thing"))  #266 (line in Coconut source)
    remove = info(  #268 (line in Coconut source)
        fmap(lambda force: ("remove", force), switch(long("force"))),  #269 (line in Coconut source)
        progDesc("Remove a thing"))  #270 (line in Coconut source)
    cli = liftA2(  #272 (line in Coconut source)
        lambda verbose, cmd: (verbose, cmd),  #273 (line in Coconut source)
        switch(long("verbose")),  #274 (line in Coconut source)
        subparser((_coconut_op_U3c_U3e)(command("add", add), command("remove", remove))))  #275 (line in Coconut source)
    cli_info = info((_coconut_op_U3c_U2a_U2a_U3e)(cli, helper))  #277 (line in Coconut source)
    assert run(cli_info, ["add", "x"]) == Success((False, ("add", "x")))  #278 (line in Coconut source)
    assert run(cli_info, ["--verbose", "remove", "--force"]) == Success(  #279 (line in Coconut source)
        (True, ("remove", True)))  #280 (line in Coconut source)
    assert (  #282 (line in Coconut source)
        rendered(cli_info, ["add",])[0]  #283 (line in Coconut source)
        == "Missing: NAME\n\nUsage: greet add NAME\n\n  Add a thing")  #284 (line in Coconut source)
    assert rendered(cli_info, ["rename",])[0] == (  #286 (line in Coconut source)
        "Invalid argument `rename'\n\nUsage: greet [--verbose] COMMAND")  #287 (line in Coconut source)
    assert (  #289 (line in Coconut source)
        rendered(cli_info, [])[0]  #290 (line in Coconut source)
        == "Missing: COMMAND\n\nUsage: greet [--verbose] COMMAND")  #291 (line in Coconut source)
    help_text = rendered(cli_info, ["--help",])[0]  #293 (line in Coconut source)
    assert "Available commands:\n  add                      Add a thing\n  remove                   Remove a thing" in help_text, TYPE_CHECKING or _coconut_assert_msg('"Available commands:\\n  add                      Add a thing\\n  remove                   Remove a thing" in help_text', 'help_text', help_text)  #294 (line in Coconut source)
    # subparser's commands don't get --help, but hsubparser's do
    assert rendered(cli_info, ["add", "--help"])[0].startswith("Invalid option `--help'")  #299 (line in Coconut source)
    helped = info(hsubparser((_coconut_op_U3c_U3e)(command("add", add), command("remove", remove))))  #300 (line in Coconut source)
    assert rendered(helped, ["add", "--help"]) == (  #301 (line in Coconut source)
        "Usage: greet add NAME\n\n  Add a thing\n\nAvailable options:\n  -h,--help                Show this help text",  #302 (line in Coconut source)
        ExitSuccess())  #303 (line in Coconut source)
    assert run(helped, ["remove",]) == Success(("remove", False))  #305 (line in Coconut source)



def test_version_and_exit():  #308 (line in Coconut source)
    versioned = info((_coconut_op_U3c_U2a_U2a_U3e)(switch(long("x")), simpleVersioner("1.2.3")))  #309 (line in Coconut source)
    assert rendered(versioned, ["--version",]) == ("1.2.3", ExitSuccess())  #310 (line in Coconut source)
    assert "version" not in rendered(versioned, ["-y",])[0]  #311 (line in Coconut source)
    assert unIO(handleParseResult(Success(5))) == 5  #312 (line in Coconut source)
    err = raised(lambda: unIO(handleParseResult(run(greet_info, []))))  #313 (line in Coconut source)
    assert (isinstance)(err, SystemExit) and err.code == 1  #314 (line in Coconut source)
    assert (isinstance)(run(greet_info, []), Failure)  #315 (line in Coconut source)
