#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcd7cf5f0

# Compiled with Coconut version 3.3.1-post_dev10
# This file was compiled from ../../prelude-source/tests/test_base_modules.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for System.IO.Error, System.Console.GetOpt, Data.Typeable, Data.Dynamic, Numeric.Natural, and the other smaller base modules."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import io  #3 (line in Coconut source)

from prelude import Just  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude import Right  #5 (line in Coconut source)
from prelude import show  #5 (line in Coconut source)
from prelude import userError  #5 (line in Coconut source)
from prelude.base.io import IO  #6 (line in Coconut source)
from prelude.base.io import unIO  #6 (line in Coconut source)
import prelude.System.IO.Error as E  #7 (line in Coconut source)
from prelude.System.IO import openFile  #8 (line in Coconut source)
from prelude.System.IO import ReadMode  #8 (line in Coconut source)
from prelude.System.IO import hGetLine  #8 (line in Coconut source)


@_coconut_tco  #11 (line in Coconut source)
def _raising(exc: BaseException) -> IO:  #11 (line in Coconut source)
    from prelude.Control.Exception import throwIO  #12 (line in Coconut source)
    return _coconut_tail_call(throwIO, exc)  #13 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raising)  #11 (line in Coconut source)


def test_IOError_types_and_show() -> None:  #16 (line in Coconut source)
    e = E.mkIOError(E.doesNotExistErrorType, "loadConfig", nothing, Just("app.cfg"))  #17 (line in Coconut source)
    assert (isinstance)(e, FileNotFoundError)  #18 (line in Coconut source)
    assert show(e) == "app.cfg: loadConfig: does not exist"  #19 (line in Coconut source)
    assert E.isDoesNotExistError(e) and not E.isPermissionError(e)  #20 (line in Coconut source)
    assert E.ioeGetFileName(e) == Just("app.cfg")  #21 (line in Coconut source)
    assert E.ioeGetLocation(e) == "loadConfig"  #22 (line in Coconut source)
    assert E.ioeGetHandle(e) == nothing  #23 (line in Coconut source)
    assert show(userError("boom")) == "user error (boom)"  #24 (line in Coconut source)
    assert E.isUserError(userError("boom"))  #25 (line in Coconut source)
    assert E.ioeGetErrorString(userError("boom")) == "boom"  #26 (line in Coconut source)
    assert E.ioeGetErrorString(e) == "does not exist"  #27 (line in Coconut source)
    assert (show(E.annotateIOError(userError("bad"), "parse", nothing, Just("in.txt"))) == "in.txt: parse: user error (bad)")  #28 (line in Coconut source)
    assert E.isFullError(OSError(28, "No space left on device"))  #32 (line in Coconut source)
    assert E.isAlreadyExistsError(FileExistsError(17, "File exists"))  #33 (line in Coconut source)
    assert E.isResourceVanishedError(BrokenPipeError())  #34 (line in Coconut source)
    assert show(E.permissionErrorType) == "permission denied"  #35 (line in Coconut source)
    assert E.ioeGetErrorType(ValueError("x")) == E.ioeGetErrorType(OSError("x"))  # OtherError  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_IOError_types_and_show)  #16 (line in Coconut source)


def test_IOError_setters_are_pure() -> None:  #39 (line in Coconut source)
    e = FileNotFoundError(2, "No such file or directory", "x.txt")  #40 (line in Coconut source)
    e2 = E.ioeSetLocation(E.ioeSetErrorString(e, "gone"), "readConfig")  #41 (line in Coconut source)
    assert show(e2) == "x.txt: readConfig: does not exist (gone)"  #42 (line in Coconut source)
    assert show(e) == "x.txt: does not exist (No such file or directory)"  #43 (line in Coconut source)
    assert (isinstance)(E.ioeSetErrorType(e, E.permissionErrorType), PermissionError)  #44 (line in Coconut source)
    assert E.ioeGetFileName(E.ioeSetFileName(userError("u"), "f")) == Just("f")  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_IOError_setters_are_pure)  #39 (line in Coconut source)


def test_catching_IOErrors() -> None:  #48 (line in Coconut source)
    missing = unIO(E.tryIOError(openFile("/nonexistent/dir/x", ReadMode())))  #49 (line in Coconut source)
    assert (isinstance)(missing, Left) and E.isDoesNotExistError(missing.x)  #50 (line in Coconut source)
    assert unIO(E.tryIOError(IO(lambda: 1))) == Right(1)  #51 (line in Coconut source)
    caught = unIO(E.catchIOError(_raising(PermissionError(13, "Permission denied", "/x")), lambda e: IO(lambda: show(e))))  #52 (line in Coconut source)
    assert caught == "/x: permission denied (Permission denied)", _coconut_assert_msg('caught == "/x: permission denied (Permission denied)"', 'caught', caught)  #53 (line in Coconut source)
    from prelude.Control.Exception import try_  #54 (line in Coconut source)
    not_io = unIO(try_(E.catchIOError(_raising(ValueError("v")), lambda _: IO(lambda: "no"))))  #55 (line in Coconut source)
    assert (isinstance)(not_io, Left) and (isinstance)(not_io.x, ValueError)  # not an IOError, so not caught  #56 (line in Coconut source)
    assert (isinstance)(unIO(try_(E.tryIOError(_raising(ValueError("w"))))), Left)  #57 (line in Coconut source)
    modified = unIO(E.tryIOError(E.modifyIOError(_coconut_complex_partial(E.ioeSetLocation, {1: "here"}, 2, ()), _raising(FileExistsError(17, "File exists", "f")))))  #58 (line in Coconut source)
    assert show(modified.x) == "f: here: already exists (File exists)"  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catching_IOErrors)  #48 (line in Coconut source)


def test_end_of_file_is_an_IOError() -> None:  #64 (line in Coconut source)
    handle = io.StringIO("")  #65 (line in Coconut source)
    handle.name = "<stdin>"  # type: ignore  # NOQA (naming a test handle)  #66 (line in Coconut source)
    eof = unIO(E.tryIOError(hGetLine(handle)))  #67 (line in Coconut source)
    assert (isinstance)(eof, Left) and E.isEOFError(eof.x)  #68 (line in Coconut source)
    assert (isinstance)(eof.x, EOFError)  # Python code can still catch EOFError  #69 (line in Coconut source)
    assert show(eof.x) == "<stdin>: hGetLine: end of file"  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_end_of_file_is_an_IOError)  #64 (line in Coconut source)


def test_GetOpt() -> None:  #73 (line in Coconut source)
    from prelude.System.Console.GetOpt import Option  #74 (line in Coconut source)
    from prelude.System.Console.GetOpt import NoArg  #74 (line in Coconut source)
    from prelude.System.Console.GetOpt import ReqArg  #74 (line in Coconut source)
    from prelude.System.Console.GetOpt import OptArg  #74 (line in Coconut source)
    from prelude.System.Console.GetOpt import Permute  #74 (line in Coconut source)
    from prelude.System.Console.GetOpt import RequireOrder  #74 (line in Coconut source)
    from prelude.System.Console.GetOpt import ReturnInOrder  #74 (line in Coconut source)
    from prelude.System.Console.GetOpt import getOpt  #74 (line in Coconut source)
    from prelude.System.Console.GetOpt import getOpt_  #74 (line in Coconut source)
    from prelude.System.Console.GetOpt import usageInfo  #74 (line in Coconut source)
    options = [Option("v", ["verbose",], NoArg("verbose"), "chatty output"), Option("o", ["output",], ReqArg(lambda f: ("output", f), "FILE"), "output FILE"), Option("l", ["level", "lev"], OptArg(lambda n: ("level", n), "N"), "level\nsecond line"), Option("", ["version",], NoArg("version"), "show version")]  #86 (line in Coconut source)
    args = ["-v", "--output=out.txt", "in.txt", "-lo", "x", "--lev=3", "-ofile", "--", "-v"]  #92 (line in Coconut source)
    assert getOpt(Permute(), options, args) == (["verbose", ("output", "out.txt"), ("level", Just("o")), ("level", Just("3")), ("output", "file")], ["in.txt", "x", "-v"], [])  #93 (line in Coconut source)
    assert getOpt(RequireOrder(), options, ["-v", "in.txt", "-v"]) == (["verbose",], ["in.txt", "-v"], [])  #98 (line in Coconut source)
    assert getOpt(ReturnInOrder(lambda a: ("arg", a)), options, ["a", "-v", "--", "-c"]) == ([("arg", "a"), "verbose", ("arg", "-c")], [], [])  #99 (line in Coconut source)
    opts, non_opts, errors = getOpt(Permute(), options, ["--verb", "-x", "--ver", "-o"])  #104 (line in Coconut source)
    assert opts == ["verbose",] and non_opts == []  #105 (line in Coconut source)
    assert errors == ["option `--ver' is ambiguous; could be one of:\n  -v  --verbose  chatty output\n      --version  show version\n", "option `-o' requires an argument FILE\n", "unrecognized option `-x'\n"]  #106 (line in Coconut source)
    assert getOpt(Permute(), options, ["--verbose=1",])[2] == ["option `--verbose' doesn't allow an argument\n",]  #111 (line in Coconut source)
    assert getOpt_(Permute(), options, ["-vxv", "--nope"]) == (["verbose", "verbose"], [], ["-x", "--nope"], [])  #112 (line in Coconut source)
    assert usageInfo("Usage: prog [OPTION...] files...", options) == """Usage: prog [OPTION...] files...
  -v       --verbose               chatty output
  -o FILE  --output=FILE           output FILE
  -l[N]    --level[=N], --lev[=N]  level
                                   second line
           --version               show version
"""  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_GetOpt)  #73 (line in Coconut source)


def test_typeable() -> None:  #122 (line in Coconut source)
    from prelude import show  #123 (line in Coconut source)
    from prelude import Just  #123 (line in Coconut source)
    from prelude import nothing  #123 (line in Coconut source)
    from prelude.Data.Typeable import Refl  #124 (line in Coconut source)
    from prelude.Data.Typeable import cast  #124 (line in Coconut source)
    from prelude.Data.Typeable import eqT  #124 (line in Coconut source)
    from prelude.Data.Typeable import funResultTy  #124 (line in Coconut source)
    from prelude.Data.Typeable import splitTyConApp  #124 (line in Coconut source)
    from prelude.Data.Typeable import typeOf  #124 (line in Coconut source)
    from prelude.Data.Typeable import typeRep  #124 (line in Coconut source)
    from prelude.Data.Typeable import typeRepArgs  #124 (line in Coconut source)
    from prelude.Data.Typeable import tyConName  #124 (line in Coconut source)
    from prelude.Data.Typeable import typeRepTyCon  #124 (line in Coconut source)
    assert show(typeOf(1)) == "Integer"  #136 (line in Coconut source)
    assert show(typeOf("ab")) == "[Char]"  #137 (line in Coconut source)
    assert show(typeOf(Just([1, 2]))) == "Maybe [Integer]"  #138 (line in Coconut source)
    assert show(typeOf((1, "a"))) == "(Integer,[Char])"  #139 (line in Coconut source)
    assert typeOf(1) == typeRep(int)  #140 (line in Coconut source)
    assert tyConName(typeRepTyCon(typeOf(Just(1)))) == "Maybe"  #141 (line in Coconut source)
    assert typeRepArgs(typeOf(Just(1))) == [typeRep(int),]  #142 (line in Coconut source)
    assert splitTyConApp(typeOf(Just(1)))[1] == [typeRep(int),]  #143 (line in Coconut source)
    assert cast(int, 3) == Just(3)  #144 (line in Coconut source)
    assert cast(str, 3) == nothing  #145 (line in Coconut source)
    assert eqT(int, int) == Just(Refl())  #146 (line in Coconut source)
    assert eqT(int, str) == nothing  #147 (line in Coconut source)

    def inc(x: int) -> int:  #149 (line in Coconut source)
        return x + 1  #150 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inc, None, {"int": lambda: int})  #149 (line in Coconut source)


    assert show(typeOf(inc)) == "Integer -> Integer"  #152 (line in Coconut source)
    assert funResultTy(typeOf(inc), typeRep(int)) == Just(typeRep(int))  #153 (line in Coconut source)
    assert funResultTy(typeOf(inc), typeRep(str)) == nothing  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_typeable)  #122 (line in Coconut source)


def test_dynamic() -> None:  #157 (line in Coconut source)
    import pytest  #158 (line in Coconut source)
    from prelude import show  #159 (line in Coconut source)
    from prelude import Just  #159 (line in Coconut source)
    from prelude import nothing  #159 (line in Coconut source)
    from prelude.Control.Exception import ErrorCall  #160 (line in Coconut source)
    from prelude.Data.Dynamic import dynApp  #161 (line in Coconut source)
    from prelude.Data.Dynamic import dynApply  #161 (line in Coconut source)
    from prelude.Data.Dynamic import dynTypeRep  #161 (line in Coconut source)
    from prelude.Data.Dynamic import fromDyn  #161 (line in Coconut source)
    from prelude.Data.Dynamic import fromDynamic  #161 (line in Coconut source)
    from prelude.Data.Dynamic import toDyn  #161 (line in Coconut source)
    from prelude.Data.Typeable import typeRep  #162 (line in Coconut source)

    def inc(x: int) -> int:  #164 (line in Coconut source)
        return x + 1  #165 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inc, None, {"int": lambda: int})  #164 (line in Coconut source)


    d = toDyn(1)  #167 (line in Coconut source)
    assert show(d) == "<<Integer>>"  #168 (line in Coconut source)
    assert dynTypeRep(d) == typeRep(int)  #169 (line in Coconut source)
    assert fromDynamic(int, d) == Just(1)  #170 (line in Coconut source)
    assert fromDynamic(str, d) == nothing  #171 (line in Coconut source)
    assert fromDyn(d, 0) == 1  #172 (line in Coconut source)
    assert fromDyn(d, "x") == "x"  #173 (line in Coconut source)
    assert (fmap)(_coconut_complex_partial(fromDyn, {1: 0}, 2, ()), dynApply(toDyn(inc), d)) == Just(2)  #174 (line in Coconut source)
    assert dynApply(toDyn(inc), toDyn("s")) == nothing  #175 (line in Coconut source)
    assert fromDyn(dynApp(toDyn(inc), d), 0) == 2  #176 (line in Coconut source)
    with pytest.raises(ErrorCall):  #177 (line in Coconut source)
        dynApp(toDyn(inc), toDyn("s"))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dynamic)  #157 (line in Coconut source)


def test_mfix() -> None:  #181 (line in Coconut source)
    import pytest  #182 (line in Coconut source)
    from prelude import pure  #183 (line in Coconut source)
    from prelude import fmap  #183 (line in Coconut source)
    from prelude.Control.Exception import NonTermination  #184 (line in Coconut source)
    from prelude.Control.Exception import FixIOException  #184 (line in Coconut source)
    from prelude.Control.Monad.Fix import mfix  #185 (line in Coconut source)
    from prelude.Control.Monad.Fix import fixIO  #185 (line in Coconut source)
    from prelude.Control.Monad.Fix import fix  #185 (line in Coconut source)
    from prelude.Control.Monad.State import runState  #186 (line in Coconut source)
    from prelude.Control.Monad.State import State  #186 (line in Coconut source)
    from prelude.Control.Monad.Reader import runReader  #187 (line in Coconut source)
    from prelude.Control.Monad.Reader import ask  #187 (line in Coconut source)
    from prelude.Data.Functor.Identity import Identity  #188 (line in Coconut source)

    assert fix(lambda rec: lambda n: 1 if n == 0 else n * rec()(n - 1))(5) == 120  #190 (line in Coconut source)
    ones = mfix(lambda xs: Just((1, xs)))  #191 (line in Coconut source)
    assert ones.x[0] == 1 and ones.x[1]()[1]()[0] == 1  #192 (line in Coconut source)
    assert mfix(lambda xs: nothing) == nothing  #193 (line in Coconut source)
    knotted = mfix(lambda k: Right(k))  #194 (line in Coconut source)
    assert knotted.x() is knotted.x  #195 (line in Coconut source)
    pairs = mfix(lambda k: [(1, k), (2, k)])  #196 (line in Coconut source)
    assert pairs[0][1]() == (1, pairs[0][1]) and pairs[1][1]()[0] == 2  #197 (line in Coconut source)
    cyclic = unIO(fixIO(lambda k: pure((5, k))))  #198 (line in Coconut source)
    assert cyclic[1]()[0] == 5  #199 (line in Coconut source)
    with pytest.raises(FixIOException):  #200 (line in Coconut source)
        unIO(fixIO(lambda k: pure(k())))  #201 (line in Coconut source)
    with pytest.raises(NonTermination):  #202 (line in Coconut source)
        mfix(lambda k: Just(k()))  #203 (line in Coconut source)
    reader_fn = mfix(lambda k: (lambda r: (r, k)))  #204 (line in Coconut source)
    assert reader_fn(3)[1]()[0] == 3  #205 (line in Coconut source)
    (st_val, st_knot), st_final = runState(mfix(lambda k: State(lambda s: ((s, k), s + 1))), 10)  #206 (line in Coconut source)
    assert st_val == 10 and st_knot()[0] == 10 and st_final == 11  #207 (line in Coconut source)
    rd = runReader(mfix(lambda k: (fmap)(lambda env: (env, k), ask)), 7)  #208 (line in Coconut source)
    assert rd[1]()[0] == 7  #209 (line in Coconut source)
    assert mfix(lambda k: Identity((1, k))).runIdentity[1]()[0] == 1  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mfix)  #181 (line in Coconut source)


def test_natural() -> None:  #213 (line in Coconut source)
    import pytest  #214 (line in Coconut source)
    from prelude import succ  #215 (line in Coconut source)
    from prelude import pred  #215 (line in Coconut source)
    from prelude.Control.Exception import Underflow  #216 (line in Coconut source)
    from prelude.Numeric.Natural import Natural  #217 (line in Coconut source)
    from prelude.Numeric.Natural import minusNaturalMaybe  #217 (line in Coconut source)

    assert Natural(3) + 4 == 7 and (isinstance)(Natural(3) + 4, Natural)  #219 (line in Coconut source)
    assert (isinstance)(Natural(3) * 2, Natural) and Natural(7) // 2 == 3  #220 (line in Coconut source)
    assert show(Natural(12)) == "12"  #221 (line in Coconut source)
    assert minusNaturalMaybe(Natural(2), Natural(3)) == nothing  #222 (line in Coconut source)
    assert minusNaturalMaybe(Natural(5), Natural(3)) == Just(Natural(2))  #223 (line in Coconut source)
    assert succ(Natural(0)) == 1  #224 (line in Coconut source)
    pytest.raises(Underflow, (_coconut_minus), Natural(2), 3)  #225 (line in Coconut source)
    with pytest.raises(Underflow):  #226 (line in Coconut source)
        Natural(-1)  #227 (line in Coconut source)
    with pytest.raises(Underflow):  #228 (line in Coconut source)
        pred(Natural(0))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_natural)  #213 (line in Coconut source)


def test_functor_classes() -> None:  #232 (line in Coconut source)
    from prelude import compare  #233 (line in Coconut source)
    from prelude import lt  #233 (line in Coconut source)
    from prelude import gt  #233 (line in Coconut source)
    from prelude import showsPrec  #233 (line in Coconut source)
    from prelude import Ordering  #233 (line in Coconut source)
    from prelude.base.show import ShowS  #234 (line in Coconut source)
    from prelude.Data.Functor.Classes import liftEq  #235 (line in Coconut source)
    from prelude.Data.Functor.Classes import liftCompare  #235 (line in Coconut source)
    from prelude.Data.Functor.Classes import liftShowsPrec  #235 (line in Coconut source)
    from prelude.Data.Functor.Classes import eq1  #235 (line in Coconut source)
    from prelude.Data.Functor.Classes import compare1  #235 (line in Coconut source)
    from prelude.Data.Functor.Classes import showsPrec1  #235 (line in Coconut source)
    from prelude.Data.Functor.Classes import eq2  #235 (line in Coconut source)
    from prelude.Data.Functor.Classes import compare2  #235 (line in Coconut source)
    from prelude.Data.Functor.Classes import showsPrec2  #235 (line in Coconut source)
    from prelude.Data.Functor.Classes import showsUnaryWith  #235 (line in Coconut source)
    from prelude.Data.Functor.Classes import showsBinaryWith  #235 (line in Coconut source)
    def len_eq(n: int, s: str) -> bool:  #248 (line in Coconut source)
        return n == len(s)  #248 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(len_eq, None, {"int": lambda: int, "str": lambda: str, "bool": lambda: bool})  #248 (line in Coconut source)


    @_coconut_tco  #249 (line in Coconut source)
    def len_compare(n: int, s: str) -> Ordering:  #249 (line in Coconut source)
        return _coconut_tail_call(compare, n, len(s))  #249 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(len_compare, None, {"int": lambda: int, "str": lambda: str, "Ordering": lambda: Ordering})  #249 (line in Coconut source)


    @_coconut_tco  #250 (line in Coconut source)
    def times_ten(d: int, x: int) -> ShowS:  #250 (line in Coconut source)
        return _coconut_tail_call(showsPrec, d, x * 10)  #250 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(times_ten, None, {"int": lambda: int, "ShowS": lambda: ShowS})  #250 (line in Coconut source)


    assert liftEq(len_eq, [1, 2], ["a", "bb"])  #252 (line in Coconut source)
    assert not liftEq(len_eq, [1, 2], ["a", "b"])  #253 (line in Coconut source)
    assert not liftEq((_coconut.operator.eq), [1,], [1, 2])  #254 (line in Coconut source)
    assert liftCompare(len_compare, [3,], ["a", "bb"]) == gt  #255 (line in Coconut source)
    assert liftCompare(compare, [1, 2], [1, 2, 3]) == lt  #256 (line in Coconut source)
    assert compare1(nothing, Just(1)) == lt and compare1(Just(2), Just(1)) == gt  #257 (line in Coconut source)
    assert eq1(Just(1), Just(1)) and not eq1(Just(1), nothing)  #258 (line in Coconut source)
    assert compare1(Left(5), Right(1)) == lt and compare2(Left(1), Left(2)) == lt  #259 (line in Coconut source)
    assert eq2((1, "a"), (1, "a")) and compare2((1, 2), (1, 1)) == gt  #260 (line in Coconut source)
    assert showsPrec1(11, Just(-3))("") == "(Just (-3))"  #261 (line in Coconut source)
    assert showsPrec1(0, "ab")("") == '"ab"'  #262 (line in Coconut source)
    assert showsPrec2(11, Left("x"))("") == '(Left "x")'  #263 (line in Coconut source)
    assert liftShowsPrec(times_ten, lambda xs: lambda s: "list" + s, 11, Just(2))("") == "(Just 20)"  #264 (line in Coconut source)
    assert liftShowsPrec(lambda d, x: showsPrec(d, x), lambda xs: lambda s: "list" + s, 0, [1,])("") == "list"  #265 (line in Coconut source)
    assert showsUnaryWith(showsPrec, "Just", 11, 3)("") == "(Just 3)"  #266 (line in Coconut source)
    assert showsBinaryWith(showsPrec, showsPrec, "Pair", 0, 1, Just(2))("") == "Pair 1 (Just 2)"  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functor_classes)  #232 (line in Coconut source)


def test_coerce() -> None:  #270 (line in Coconut source)
    if TYPE_CHECKING:  #271 (line in Coconut source)
        import typing as T  #271 (line in Coconut source)
    else:  #271 (line in Coconut source)
        try:  #271 (line in Coconut source)
            T = _coconut.typing  #271 (line in Coconut source)
        except _coconut.AttributeError as _coconut_imp_err:  #271 (line in Coconut source)
            raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #271 (line in Coconut source)
    from prelude import Maybe  #272 (line in Coconut source)
    from prelude import Either  #272 (line in Coconut source)
    from prelude.Data.Coerce import coerce  #273 (line in Coconut source)
    from prelude.Data.Monoid import Sum  #274 (line in Coconut source)
    from prelude.Data.Monoid import Product  #274 (line in Coconut source)
    from prelude.Data.Monoid import First  #274 (line in Coconut source)
    from prelude.Data.Monoid import Endo  #274 (line in Coconut source)
    from prelude.Data.Monoid import appEndo  #274 (line in Coconut source)
    from prelude.Data.Ord import Down  #275 (line in Coconut source)
    from prelude.Data.Functor.Identity import Identity  #276 (line in Coconut source)

    assert coerce(Sum[int], 3) == Sum(3) and coerce(Sum, 3) == Sum(3)  #278 (line in Coconut source)
    assert coerce(int, Sum(3)) == 3 and coerce(int, Identity(Sum(5))) == 5  #279 (line in Coconut source)
    assert coerce(T.List[Sum[int]], [1, 2]) == [Sum(1), Sum(2)]  #280 (line in Coconut source)
    assert coerce(T.Sequence[int], [Sum(1),]) == [1,]  #281 (line in Coconut source)
    assert coerce(T.Tuple[int, Sum[int]], (1, 2)) == (1, Sum(2))  #282 (line in Coconut source)
    assert coerce(Maybe[Product[int]], Just(4)) == Just(Product(4))  #283 (line in Coconut source)
    assert coerce(Either[Sum[int], str], Left(1)) == Left(Sum(1))  #284 (line in Coconut source)
    assert coerce(Either[Sum[int], Sum[int]], Right(1)) == Right(Sum(1))  #285 (line in Coconut source)
    assert coerce(First[int], Just(1)) == First(Just(1))  #286 (line in Coconut source)
    assert coerce(T.Dict[str, Sum[int]], {"a": 1}) == {"a": Sum(1)}  #287 (line in Coconut source)
    assert coerce(Identity[Sum[int]], 5) == Identity(Sum(5))  #288 (line in Coconut source)
    assert coerce(Down[int], 3) == Down(3)  #289 (line in Coconut source)

    def inc(x: int) -> int:  #291 (line in Coconut source)
        return x + 1  #292 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inc, None, {"int": lambda: int})  #291 (line in Coconut source)


    assert coerce(T.Callable[[Sum[int],], Sum[int]], inc)(Sum(1)) == Sum(2)  #294 (line in Coconut source)
    assert appEndo(coerce(Endo[int], inc))(1) == 2  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_coerce)  #270 (line in Coconut source)


def test_qsem() -> None:  #298 (line in Coconut source)
    if TYPE_CHECKING:  #299 (line in Coconut source)
        import typing as T  #299 (line in Coconut source)
    else:  #299 (line in Coconut source)
        try:  #299 (line in Coconut source)
            T = _coconut.typing  #299 (line in Coconut source)
        except _coconut.AttributeError as _coconut_imp_err:  #299 (line in Coconut source)
            raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #299 (line in Coconut source)
    import threading  #300 (line in Coconut source)
    import time  #301 (line in Coconut source)
    import pytest  #302 (line in Coconut source)
    from prelude.Control.Concurrent.QSem import newQSem  #303 (line in Coconut source)
    from prelude.Control.Concurrent.QSem import waitQSem  #303 (line in Coconut source)
    from prelude.Control.Concurrent.QSem import signalQSem  #303 (line in Coconut source)
    from prelude.Control.Concurrent.QSemN import newQSemN  #304 (line in Coconut source)
    from prelude.Control.Concurrent.QSemN import waitQSemN  #304 (line in Coconut source)
    from prelude.Control.Concurrent.QSemN import signalQSemN  #304 (line in Coconut source)

    sem = unIO(newQSem(2))  #306 (line in Coconut source)
    holders: T.List[int] = []  #307 (line in Coconut source)
    peak: T.List[int] = []  #308 (line in Coconut source)
    lock = threading.Lock()  #309 (line in Coconut source)

    def work() -> None:  #311 (line in Coconut source)
        unIO(waitQSem(sem))  #312 (line in Coconut source)
        with lock:  #313 (line in Coconut source)
            holders.append(1)  # NOQA (test bookkeeping)  #314 (line in Coconut source)
            peak.append(len(holders))  # NOQA (test bookkeeping)  #315 (line in Coconut source)
        time.sleep(0.05)  #316 (line in Coconut source)
        with lock:  #317 (line in Coconut source)
            holders.pop()  # NOQA (test bookkeeping)  #318 (line in Coconut source)
        unIO(signalQSem(sem))  #319 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(work)  #311 (line in Coconut source)


    threads = [threading.Thread(target=work) for _ in range(6)]  #321 (line in Coconut source)
    ((consume)((map)(((lambda _coconut_obj: _coconut_obj.start()) if TYPE_CHECKING else _coconut.operator.methodcaller("start")), threads)))  #322 (line in Coconut source)
    ((consume)((map)(((lambda _coconut_obj: _coconut_obj.join()) if TYPE_CHECKING else _coconut.operator.methodcaller("join")), threads)))  #327 (line in Coconut source)
    assert max(peak) == 2  #332 (line in Coconut source)

    q = unIO(newQSemN(1))  #334 (line in Coconut source)
    done: T.List[int] = []  #335 (line in Coconut source)
    waiter = threading.Thread(target=lambda: (unIO(waitQSemN(q, 3)), done.append(1)))  # NOQA (test bookkeeping)  #336 (line in Coconut source)
    waiter.start()  #337 (line in Coconut source)
    time.sleep(0.1)  #338 (line in Coconut source)
    assert done == []  #339 (line in Coconut source)
    unIO(signalQSemN(q, 2))  #340 (line in Coconut source)
    waiter.join(2)  #341 (line in Coconut source)
    assert done == [1,]  #342 (line in Coconut source)
    with pytest.raises(OSError):  #343 (line in Coconut source)
        unIO(newQSemN(-1))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_qsem)  #298 (line in Coconut source)


def test_foldable1() -> None:  #347 (line in Coconut source)
    import pytest  #348 (line in Coconut source)
    from prelude.Control.Exception import ErrorCall  #349 (line in Coconut source)
    from prelude.Data.Monoid import Sum  #350 (line in Coconut source)
    from prelude.Data.Semigroup import Max  #351 (line in Coconut source)
    from prelude.Data.List.NonEmpty import NonEmpty  #352 (line in Coconut source)
    from prelude.Data.Foldable1 import fold1  #353 (line in Coconut source)
    from prelude.Data.Foldable1 import foldMap1  #353 (line in Coconut source)
    from prelude.Data.Foldable1 import toNonEmpty  #353 (line in Coconut source)
    from prelude.Data.Foldable1 import head  #353 (line in Coconut source)
    from prelude.Data.Foldable1 import last  #353 (line in Coconut source)
    from prelude.Data.Foldable1 import maximum  #353 (line in Coconut source)
    from prelude.Data.Foldable1 import foldrMap1  #353 (line in Coconut source)
    from prelude.Data.Foldable1 import foldlMap1  #353 (line in Coconut source)
    from prelude.Data.Foldable1 import intercalate1  #353 (line in Coconut source)
    from prelude.Data.Foldable1 import foldlM1  #353 (line in Coconut source)
    from prelude.Data.Foldable1 import foldrM1  #353 (line in Coconut source)
    assert fold1([Sum(1), Sum(2)]) == Sum(3)  #366 (line in Coconut source)
    assert foldMap1(Max, [3, 1, 2]) == Max(3)  #367 (line in Coconut source)
    assert toNonEmpty((1, 2, 3)) == NonEmpty(1, [2, 3])  #368 (line in Coconut source)
    assert head(Just(5)) == 5 and last([1, 2, 3]) == 3  #369 (line in Coconut source)
    assert maximum({1: "b", 2: "a"}) == "b"  #370 (line in Coconut source)
    assert foldrMap1(str, lambda x, acc: "({_coconut_format_0}+{_coconut_format_1})".format(_coconut_format_0=(x), _coconut_format_1=(acc)), [1, 2, 3]) == "(1+(2+3))"  #371 (line in Coconut source)
    assert foldlMap1(str, lambda acc, x: "({_coconut_format_0}+{_coconut_format_1})".format(_coconut_format_0=(acc), _coconut_format_1=(x)), [1, 2, 3]) == "((1+2)+3)"  #372 (line in Coconut source)
    assert intercalate1(", ", ["a", "b", "c"]) == "a, b, c"  #373 (line in Coconut source)
    assert foldlM1(lambda a, b: Just(a - b), [10, 1, 2]) == Just(7)  #374 (line in Coconut source)
    assert foldrM1(lambda a, b: Just(a - b), [10, 1, 2]) == Just(11)  #375 (line in Coconut source)
    with pytest.raises(ErrorCall):  #376 (line in Coconut source)
        head([])  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_foldable1)  #347 (line in Coconut source)


def test_category_and_fail() -> None:  #380 (line in Coconut source)
    from prelude import bind  #381 (line in Coconut source)
    from prelude.Control.Category import andThen  #382 (line in Coconut source)
    from prelude.Control.Category import dot  #382 (line in Coconut source)
    from prelude.Control.Category import id  #382 (line in Coconut source)
    from prelude.Control.Monad.Fail import fail  #383 (line in Coconut source)

    assert bind(Just(1), lambda _: fail("no")) == nothing  #385 (line in Coconut source)
    def inc(x: int) -> int:  #386 (line in Coconut source)
        return x + 1  #386 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inc, None, {"int": lambda: int})  #386 (line in Coconut source)


    assert andThen(inc, str)(1) == "2" and dot(str, inc)(1) == "2" and id(3) == 3  #388 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_category_and_fail)  #380 (line in Coconut source)
