#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa84f33e4

# Compiled with Coconut version 3.3.1-post_dev19
# This file was compiled from ../../prelude-source/tests/test_optparse.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Options.Applicative (optparse-applicative)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev19', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
from prelude.base.operators import _coconut_op_U3c_U2a_U2a_U3e  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #10 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #10 (line in Coconut source)
from prelude.Options.Applicative import ReadM  #11 (line in Coconut source)
from prelude.Options.Applicative import str_  #11 (line in Coconut source)
from prelude.Options.Applicative import auto  #11 (line in Coconut source)
from prelude.Options.Applicative import eitherReader  #11 (line in Coconut source)
from prelude.Options.Applicative import maybeReader  #11 (line in Coconut source)
from prelude.Options.Applicative import readerError  #11 (line in Coconut source)
from prelude.Options.Applicative import long  #11 (line in Coconut source)
from prelude.Options.Applicative import short  #11 (line in Coconut source)
from prelude.Options.Applicative import metavar  #11 (line in Coconut source)
from prelude.Options.Applicative import help  #11 (line in Coconut source)
from prelude.Options.Applicative import value  #11 (line in Coconut source)
from prelude.Options.Applicative import showDefault  #11 (line in Coconut source)
from prelude.Options.Applicative import showDefaultWith  #11 (line in Coconut source)
from prelude.Options.Applicative import hidden  #11 (line in Coconut source)
from prelude.Options.Applicative import internal  #11 (line in Coconut source)
from prelude.Options.Applicative import command  #11 (line in Coconut source)
from prelude.Options.Applicative import progDesc  #11 (line in Coconut source)
from prelude.Options.Applicative import header  #11 (line in Coconut source)
from prelude.Options.Applicative import footer  #11 (line in Coconut source)
from prelude.Options.Applicative import failureCode  #11 (line in Coconut source)
from prelude.Options.Applicative import briefDesc  #11 (line in Coconut source)
from prelude.Options.Applicative import showHelpOnError  #11 (line in Coconut source)
from prelude.Options.Applicative import showHelpOnEmpty  #11 (line in Coconut source)
from prelude.Options.Applicative import option  #11 (line in Coconut source)
from prelude.Options.Applicative import strOption  #11 (line in Coconut source)
from prelude.Options.Applicative import flag  #11 (line in Coconut source)
from prelude.Options.Applicative import flag_  #11 (line in Coconut source)
from prelude.Options.Applicative import switch  #11 (line in Coconut source)
from prelude.Options.Applicative import argument  #11 (line in Coconut source)
from prelude.Options.Applicative import strArgument  #11 (line in Coconut source)
from prelude.Options.Applicative import subparser  #11 (line in Coconut source)
from prelude.Options.Applicative import hsubparser  #11 (line in Coconut source)
from prelude.Options.Applicative import simpleVersioner  #11 (line in Coconut source)
from prelude.Options.Applicative import helper  #11 (line in Coconut source)
from prelude.Options.Applicative import info  #11 (line in Coconut source)
from prelude.Options.Applicative import prefs  #11 (line in Coconut source)
from prelude.Options.Applicative import defaultPrefs  #11 (line in Coconut source)
from prelude.Options.Applicative import Success  #11 (line in Coconut source)
from prelude.Options.Applicative import Failure  #11 (line in Coconut source)
from prelude.Options.Applicative import getParseResult  #11 (line in Coconut source)
from prelude.Options.Applicative import execParserPure  #11 (line in Coconut source)
from prelude.Options.Applicative import renderFailure  #11 (line in Coconut source)
from prelude.Options.Applicative import handleParseResult  #11 (line in Coconut source)
from prelude.Options.Applicative import many  #11 (line in Coconut source)
from prelude.Options.Applicative import some  #11 (line in Coconut source)
from prelude.Options.Applicative import optional  #11 (line in Coconut source)
from .helpers import raised  #59 (line in Coconut source)


greet = liftA3(lambda name, times, loud: (name, times, loud), strOption((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("name"), short("n")), metavar("NAME")), help("Who to greet"))), option(auto, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("count"), short("c")), metavar("INT")), value(1)), showDefault), help("How many times"))), switch((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("loud"), short("l")), help("Shout"))))  #62 (line in Coconut source)
greet_info = info((_coconut_op_U3c_U2a_U2a_U3e)(greet, helper), (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(progDesc("Greet someone"), header("greet - a greeter")), footer("Have fun")))  #68 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def run(parser_info, args, parser_prefs=defaultPrefs):  #71 (line in Coconut source)
    return _coconut_tail_call_of(execParserPure)(parser_prefs, parser_info, args)  #71 (line in Coconut source)



@_coconut_tco  #74 (line in Coconut source)
def rendered(parser_info, args, parser_prefs=defaultPrefs):  #74 (line in Coconut source)
    result = run(parser_info, args, parser_prefs)  #75 (line in Coconut source)
    assert (isinstance)(result, Failure), result  #76 (line in Coconut source)
    return _coconut_tail_call_of(renderFailure)(result.failure, "greet")  #77 (line in Coconut source)



@pytest.mark.parametrize("args, expected", [(["--name", "bob"], ("bob", 1, False)), (["--name=bob", "--count", "3", "--loud"], ("bob", 3, True)), (["-n", "bob", "-c3", "-l"], ("bob", 3, True)), (["-lnbob",], ("bob", 1, True)), (["-c", "2", "-n", "x"], ("x", 2, False)), (["--count=-5", "-n", "x"], ("x", -5, False))])  #80 (line in Coconut source)
def test_options(args, expected):  #91 (line in Coconut source)
    assert run(greet_info, args) == Success(expected)  #92 (line in Coconut source)



def test_errors():  #95 (line in Coconut source)
    usage = "Usage: greet (-n|--name NAME) [-c|--count INT] [-l|--loud]"  #96 (line in Coconut source)
    assert rendered(greet_info, []) == ("Missing: (-n|--name NAME)\n\n" + usage, ExitFailure(1))  #97 (line in Coconut source)
    assert rendered(greet_info, ["-n",]) == ("The option `-n` expects an argument.\n\n" + usage, ExitFailure(1))  #98 (line in Coconut source)
    assert rendered(greet_info, ["-n", "a", "-c", "x"]) == ("option -c: cannot parse value `x'\n\n" + usage, ExitFailure(1))  #99 (line in Coconut source)
    assert rendered(greet_info, ["--nope",]) == ("Invalid option `--nope'\n\n" + usage, ExitFailure(1))  #102 (line in Coconut source)
    assert rendered(greet_info, ["-n", "a", "extra"]) == ("Invalid argument `extra'\n\n" + usage, ExitFailure(1))  #103 (line in Coconut source)
    assert rendered(greet_info, ["--loud=yes",])[0].startswith("Invalid option `--loud'")  #104 (line in Coconut source)
    assert rendered(info(greet, failureCode(3)), [])[1] == ExitFailure(3)  #105 (line in Coconut source)



def test_help():  #108 (line in Coconut source)
    text, code = rendered(greet_info, ["--help",])  #109 (line in Coconut source)
    assert code == ExitSuccess()  #110 (line in Coconut source)
    assert text == "\n".join(["greet - a greeter", "", "Usage: greet (-n|--name NAME) [-c|--count INT] [-l|--loud]", "", "  Greet someone", "", "Available options:", "  -n,--name NAME           Who to greet", "  -c,--count INT           How many times (default: 1)", "  -l,--loud                Shout", "  -h,--help                Show this help text", "", "Have fun"])  #111 (line in Coconut source)
    assert rendered(greet_info, ["-n", "x", "-h"])[1] == ExitSuccess()  #126 (line in Coconut source)
    assert rendered(info((_coconut_op_U3c_U2a_U2a_U3e)(greet, helper), (_coconut_op_U3c_U3e)(briefDesc, progDesc("hidden"))), ["-h",])[0] == ("Usage: greet (-n|--name NAME) [-c|--count INT] [-l|--loud]")  #127 (line in Coconut source)
# showHelpOnError puts the help after the error, and showHelpOnEmpty shows it for no arguments
    assert rendered(greet_info, [], prefs(showHelpOnError))[0].startswith("Missing: (-n|--name NAME)\n\ngreet - a greeter\n\nUsage:")  #131 (line in Coconut source)
    assert rendered(greet_info, [], prefs(showHelpOnEmpty)) == rendered(greet_info, ["--help",])  #134 (line in Coconut source)



def test_arguments_and_many():  #137 (line in Coconut source)
    files = liftA2(lambda n, fs: (n, fs), argument(auto, metavar("N")), many(strArgument(metavar("FILE"))))  #138 (line in Coconut source)
    assert run(info(files), ["3", "a", "-", "b"]) == Success((3, ["a", "-", "b"]))  #139 (line in Coconut source)
    assert run(info(files), ["3", "--", "-x", "--y"]) == Success((3, ["-x", "--y"]))  #140 (line in Coconut source)
    assert rendered(info(files), [])[0] == "Missing: N\n\nUsage: greet N [FILE...]"  #141 (line in Coconut source)
    some_files = some(strArgument(metavar("FILE")))  #142 (line in Coconut source)
    assert run(info(some_files), ["a", "b"]) == Success(["a", "b"])  #143 (line in Coconut source)
    assert rendered(info(some_files), [])[0] == "Missing: FILE...\n\nUsage: greet FILE..."  #144 (line in Coconut source)
    includes = many(strOption((_coconut_op_U3c_U3e)(short("I"), metavar("DIR"))))  #145 (line in Coconut source)
    assert run(info(includes), ["-Ia", "-I", "b", "-I=c"]) == Success(["a", "b", "=c"])  #146 (line in Coconut source)
    assert run(info(includes), []) == Success([])  #147 (line in Coconut source)
# many over a parser with more than one part fills in each copy before starting the next
    pairs = many(liftA2(lambda k, v: (k, v), strOption(long("key")), strOption(long("val"))))  #149 (line in Coconut source)
    assert run(info(pairs), ["--key", "a", "--val", "1", "--val", "2", "--key", "b"]) == Success([("a", "1"), ("b", "2")])  #150 (line in Coconut source)
    assert getParseResult(run(info(pairs), ["--key", "a"])) == nothing  #153 (line in Coconut source)



def test_long_argument_lists():  #156 (line in Coconut source)
    args = [str(i) for i in range(5000)]  #157 (line in Coconut source)
    assert run(info(many(argument(auto))), args) == Success(list(range(5000)))  #158 (line in Coconut source)



def test_alternatives_and_optional():  #161 (line in Coconut source)
    mode = (alt)((alt)(flag_("fast", long("fast")), flag_("slow", long("slow"))), pure("normal"))  #162 (line in Coconut source)
    assert [getParseResult(run(info(mode), args)) for args in [["--fast",], ["--slow",], []]] == [Just("fast"), Just("slow"), Just("normal")]  #163 (line in Coconut source)
# <|> commits to the side that was used
    assert rendered(info(mode), ["--fast", "--slow"])[0].startswith("Invalid option `--slow'")  #169 (line in Coconut source)
    either_one = (alt)(flag_(1, long("one")), flag_(2, long("two")))  #170 (line in Coconut source)
    assert rendered(info(either_one), [])[0] == "Missing: (--one | --two)\n\nUsage: greet (--one | --two)"  #171 (line in Coconut source)
    level = flag(0, 1, long("verbose"))  #172 (line in Coconut source)
    assert [getParseResult(run(info(level), args)) for args in [[], ["--verbose",]]] == [Just(0), Just(1)]  #173 (line in Coconut source)
    maybe_name = optional(strOption((_coconut_op_U3c_U3e)(long("name"), metavar("NAME"))))  #174 (line in Coconut source)
    assert [getParseResult(run(info(maybe_name), args)) for args in [[], ["--name", "x"]]] == [Just(nothing), Just(Just("x"))]  #175 (line in Coconut source)
    assert rendered(info(maybe_name), ["-x",])[0] == "Invalid option `-x'\n\nUsage: greet [--name NAME]"  #178 (line in Coconut source)



def test_readers():  #181 (line in Coconut source)
    positive = eitherReader(lambda s: Right(int(s)) if s.isdigit() else Left("not a number: {_coconut_format_0}".format(_coconut_format_0=(s))))  #182 (line in Coconut source)
    assert run(info(argument(positive)), ["12",]) == Success(12)  #183 (line in Coconut source)
    assert rendered(info(argument(positive)), ["x",])[0].startswith("not a number: x")  #184 (line in Coconut source)
    color = maybeReader(lambda s: Just(s.upper()) if s in ("red", "blue") else nothing)  #185 (line in Coconut source)
    assert run(info(option(color, long("color"))), ["--color", "red"]) == Success("RED")  #186 (line in Coconut source)
    assert rendered(info(option(color, long("color"))), ["--color", "pink"])[0].startswith("option --color: cannot parse value `pink'")  #187 (line in Coconut source)
    doubled = fmap(lambda x: x * 2, auto)  #190 (line in Coconut source)
    assert run(info(argument(doubled)), ["21",]) == Success(42)  #191 (line in Coconut source)
    checked = (bind)(auto, (lambda x: pure(x) if x > 0 else readerError("must be positive")))  #192 (line in Coconut source)
    assert run(info(argument(checked)), ["3",]) == Success(3)  #193 (line in Coconut source)
    assert rendered(info(argument(checked)), ["-3",])[0].startswith("Invalid option")  #194 (line in Coconut source)
    assert rendered(info(argument(checked)), ["--", "-3"])[0].startswith("must be positive")  #195 (line in Coconut source)
    assert run(info(argument(auto)), ['"quoted"',]) == Success("quoted")  #196 (line in Coconut source)
    assert run(info(argument(str_)), ['"quoted"',]) == Success('"quoted"')  #197 (line in Coconut source)
    assert ReadM.__pure__(1).run("anything") == Right(1)  #198 (line in Coconut source)



def test_defaults_and_visibility():  #201 (line in Coconut source)
    shown = option(auto, (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("size"), value(3)), showDefaultWith(lambda n: "{_coconut_format_0}px".format(_coconut_format_0=(n)))), help("Size")))  #202 (line in Coconut source)
    secret = switch((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("secret"), hidden), help("Shh")))  #203 (line in Coconut source)
    gone = switch((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(long("gone"), internal), help("Gone")))  #204 (line in Coconut source)
    p = liftA3(lambda a, b, c: (a, b, c), shown, secret, gone)  #205 (line in Coconut source)
    text = rendered(info((_coconut_op_U3c_U2a_U2a_U3e)(p, helper)), ["--help",])[0]  #206 (line in Coconut source)
    assert text.splitlines()[0] == "Usage: greet [--size ARG]"  #207 (line in Coconut source)
    assert "  --size ARG               Size (default: 3px)" in text, _coconut_assert_msg('"  --size ARG               Size (default: 3px)" in text', 'text', text)  #208 (line in Coconut source)
    assert "  --secret                 Shh" in text, _coconut_assert_msg('"  --secret                 Shh" in text', 'text', text)  #209 (line in Coconut source)
    assert "gone" not in text, _coconut_assert_msg('"gone" not in text', 'text', text)  #210 (line in Coconut source)
    assert run(info(p), ["--gone", "--secret"]) == Success((3, True, True))  #211 (line in Coconut source)



def test_subcommands():  #214 (line in Coconut source)
    add = info(fmap(lambda name: ("add", name), strArgument(metavar("NAME"))), progDesc("Add a thing"))  #215 (line in Coconut source)
    remove = info(fmap(lambda force: ("remove", force), switch(long("force"))), progDesc("Remove a thing"))  #216 (line in Coconut source)
    cli = liftA2(lambda verbose, cmd: (verbose, cmd), switch(long("verbose")), subparser((_coconut_op_U3c_U3e)(command("add", add), command("remove", remove))))  #217 (line in Coconut source)
    cli_info = info((_coconut_op_U3c_U2a_U2a_U3e)(cli, helper))  #222 (line in Coconut source)
    assert run(cli_info, ["add", "x"]) == Success((False, ("add", "x")))  #223 (line in Coconut source)
    assert run(cli_info, ["--verbose", "remove", "--force"]) == Success((True, ("remove", True)))  #224 (line in Coconut source)
    assert rendered(cli_info, ["add",])[0] == "Missing: NAME\n\nUsage: greet add NAME"  #225 (line in Coconut source)
    assert rendered(cli_info, ["rename",])[0] == "Invalid argument `rename'\n\nUsage: greet [--verbose] COMMAND"  #226 (line in Coconut source)
    assert rendered(cli_info, [])[0] == "Missing: COMMAND\n\nUsage: greet [--verbose] COMMAND"  #227 (line in Coconut source)
    help_text = rendered(cli_info, ["--help",])[0]  #228 (line in Coconut source)
    assert "Available commands:\n  add                      Add a thing\n  remove                   Remove a thing" in help_text, _coconut_assert_msg('"Available commands:\\n  add                      Add a thing\\n  remove                   Remove a thing" in help_text', 'help_text', help_text)  #229 (line in Coconut source)
# subparser's commands don't get --help, but hsubparser's do
    assert rendered(cli_info, ["add", "--help"])[0].startswith("Invalid option `--help'")  #234 (line in Coconut source)
    helped = info(hsubparser((_coconut_op_U3c_U3e)(command("add", add), command("remove", remove))))  #235 (line in Coconut source)
    assert rendered(helped, ["add", "--help"]) == ("Usage: greet add NAME\n\n  Add a thing\n\nAvailable options:\n  -h,--help                Show this help text", ExitSuccess())  #236 (line in Coconut source)
    assert run(helped, ["remove",]) == Success(("remove", False))  #240 (line in Coconut source)



def test_version_and_exit():  #243 (line in Coconut source)
    versioned = info((_coconut_op_U3c_U2a_U2a_U3e)(switch(long("x")), simpleVersioner("1.2.3")))  #244 (line in Coconut source)
    assert rendered(versioned, ["--version",]) == ("1.2.3", ExitSuccess())  #245 (line in Coconut source)
    assert "version" not in rendered(versioned, ["-y",])[0]  #246 (line in Coconut source)
    assert unIO(handleParseResult(Success(5))) == 5  #247 (line in Coconut source)
    err = raised(lambda: unIO(handleParseResult(run(greet_info, []))))  #248 (line in Coconut source)
    assert (isinstance)(err, SystemExit) and err.code == 1  #249 (line in Coconut source)
    assert (isinstance)(run(greet_info, []), Failure)  #250 (line in Coconut source)
