#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd67013cd

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_base_modules.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for System.IO.Error, System.Console.GetOpt, Data.Typeable, Data.Dynamic, Numeric.Natural, and the other smaller base modules."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import io  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #4 (line in Coconut source)

from prelude import Just  #6 (line in Coconut source)
from prelude import nothing  #6 (line in Coconut source)
from prelude import Left  #6 (line in Coconut source)
from prelude import Right  #6 (line in Coconut source)
from prelude import show  #6 (line in Coconut source)
from prelude import userError  #6 (line in Coconut source)
from prelude import Maybe  #6 (line in Coconut source)
from prelude.Data.Monoid import Sum  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
import prelude.System.IO.Error as E  #9 (line in Coconut source)
from prelude.System.IO import openFile  #10 (line in Coconut source)
from prelude.System.IO import ReadMode  #10 (line in Coconut source)
from prelude.System.IO import hGetLine  #10 (line in Coconut source)


@_coconut_tco  #13 (line in Coconut source)
def _raising(exc: BaseException) -> IO:  #13 (line in Coconut source)
    from prelude.Control.Exception import throwIO  #14 (line in Coconut source)
    return _coconut_tail_call_of(throwIO)(exc)  #15 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raising)  #13 (line in Coconut source)


def test_IOError_types_and_show() -> None:  #18 (line in Coconut source)
    e = E.mkIOError(E.doesNotExistErrorType, "loadConfig", nothing, Just("app.cfg"))  #19 (line in Coconut source)
    assert (isinstance)(e, FileNotFoundError)  #20 (line in Coconut source)
    assert show(e) == "app.cfg: loadConfig: does not exist"  #21 (line in Coconut source)
    assert E.isDoesNotExistError(e) and not E.isPermissionError(e)  #22 (line in Coconut source)
    assert E.ioeGetFileName(e) == Just("app.cfg")  #23 (line in Coconut source)
    assert E.ioeGetLocation(e) == "loadConfig"  #24 (line in Coconut source)
    assert E.ioeGetHandle(e) == nothing  #25 (line in Coconut source)
    assert show(userError("boom")) == "user error (boom)"  #26 (line in Coconut source)
    assert E.isUserError(userError("boom"))  #27 (line in Coconut source)
    assert E.ioeGetErrorString(userError("boom")) == "boom"  #28 (line in Coconut source)
    assert E.ioeGetErrorString(e) == "does not exist"  #29 (line in Coconut source)
    assert (  #30 (line in Coconut source)
        show(E.annotateIOError(userError("bad"), "parse", nothing, Just("in.txt")))  #31 (line in Coconut source)
        == "in.txt: parse: user error (bad)")  #32 (line in Coconut source)
    assert E.isFullError(OSError(28, "No space left on device"))  #34 (line in Coconut source)
    assert E.isAlreadyExistsError(FileExistsError(17, "File exists"))  #35 (line in Coconut source)
    assert E.isResourceVanishedError(BrokenPipeError())  #36 (line in Coconut source)
    assert show(E.permissionErrorType) == "permission denied"  #37 (line in Coconut source)
    assert E.ioeGetErrorType(ValueError("x")) == E.ioeGetErrorType(OSError("x"))  # OtherError  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_IOError_types_and_show)  #18 (line in Coconut source)


def test_IOError_setters_are_pure() -> None:  #41 (line in Coconut source)
    e = FileNotFoundError(2, "No such file or directory", "x.txt")  #42 (line in Coconut source)
    e2 = E.ioeSetLocation(E.ioeSetErrorString(e, "gone"), "readConfig")  #43 (line in Coconut source)
    assert show(e2) == "x.txt: readConfig: does not exist (gone)"  #44 (line in Coconut source)
    assert show(e) == "x.txt: does not exist (No such file or directory)"  #45 (line in Coconut source)
    assert (isinstance)(E.ioeSetErrorType(e, E.permissionErrorType), PermissionError)  #46 (line in Coconut source)
    assert E.ioeGetFileName(E.ioeSetFileName(userError("u"), "f")) == Just("f")  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_IOError_setters_are_pure)  #41 (line in Coconut source)


def test_catching_IOErrors() -> None:  #50 (line in Coconut source)
    missing = unIO(E.tryIOError(openFile("/nonexistent/dir/x", ReadMode())))  #51 (line in Coconut source)
    assert (isinstance)(missing, Left) and E.isDoesNotExistError(missing.x)  #52 (line in Coconut source)
    assert unIO(E.tryIOError(IO(lambda: 1))) == Right(1)  #53 (line in Coconut source)
    caught = unIO(E.catchIOError(_raising(PermissionError(13, "Permission denied", "/x")), lambda e: IO(lambda: show(e))))  #54 (line in Coconut source)
    assert caught == "/x: permission denied (Permission denied)", _coconut_assert_msg('caught == "/x: permission denied (Permission denied)"', 'caught', caught)  #55 (line in Coconut source)
    from prelude.Control.Exception import try_  #56 (line in Coconut source)
    not_io = unIO(try_(E.catchIOError(_raising(ValueError("v")), lambda _: IO(lambda: "no"))))  #57 (line in Coconut source)
    assert (isinstance)(not_io, Left) and (isinstance)(not_io.x, ValueError)  # not an IOError, so not caught  #58 (line in Coconut source)
    assert (isinstance)(unIO(try_(E.tryIOError(_raising(ValueError("w"))))), Left)  #59 (line in Coconut source)
    modified = unIO(  #60 (line in Coconut source)
        E.tryIOError(E.modifyIOError(_coconut_complex_partial(E.ioeSetLocation, {1: "here"}, 2, ()), _raising(FileExistsError(17, "File exists", "f")))))  #61 (line in Coconut source)
    assert show(modified.x) == "f: here: already exists (File exists)"  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catching_IOErrors)  #50 (line in Coconut source)


def test_end_of_file_is_an_IOError() -> None:  #66 (line in Coconut source)
    handle = io.StringIO("")  #67 (line in Coconut source)
    handle.name = "<stdin>"  # type: ignore  # NOQA (naming a test handle)  #68 (line in Coconut source)
    eof = unIO(E.tryIOError(hGetLine(handle)))  #69 (line in Coconut source)
    assert (isinstance)(eof, Left) and E.isEOFError(eof.x)  #70 (line in Coconut source)
    assert (isinstance)(eof.x, EOFError)  # Python code can still catch EOFError  #71 (line in Coconut source)
    assert show(eof.x) == "<stdin>: hGetLine: end of file"  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_end_of_file_is_an_IOError)  #66 (line in Coconut source)


def test_GetOpt() -> None:  #75 (line in Coconut source)
    from prelude.System.Console.GetOpt import Option  #76 (line in Coconut source)
    from prelude.System.Console.GetOpt import NoArg  #76 (line in Coconut source)
    from prelude.System.Console.GetOpt import ReqArg  #76 (line in Coconut source)
    from prelude.System.Console.GetOpt import OptArg  #76 (line in Coconut source)
    from prelude.System.Console.GetOpt import Permute  #76 (line in Coconut source)
    from prelude.System.Console.GetOpt import RequireOrder  #76 (line in Coconut source)
    from prelude.System.Console.GetOpt import ReturnInOrder  #76 (line in Coconut source)
    from prelude.System.Console.GetOpt import getOpt  #76 (line in Coconut source)
    from prelude.System.Console.GetOpt import getOpt_  #76 (line in Coconut source)
    from prelude.System.Console.GetOpt import usageInfo  #76 (line in Coconut source)
    options = [  #88 (line in Coconut source)
        Option("v", ["verbose",], NoArg("verbose"), "chatty output"),  #89 (line in Coconut source)
        Option("o", ["output",], ReqArg(lambda f: ("output", f), "FILE"), "output FILE"),  #90 (line in Coconut source)
        Option("l", ["level", "lev"], OptArg(lambda n: ("level", n), "N"), "level\nsecond line"),  #91 (line in Coconut source)
        Option("", ["version",], NoArg("version"), "show version")]  #92 (line in Coconut source)
    args = ["-v", "--output=out.txt", "in.txt", "-lo", "x", "--lev=3", "-ofile", "--", "-v"]  #94 (line in Coconut source)
    assert getOpt(Permute(), options, args) == (  #95 (line in Coconut source)
        ["verbose", ("output", "out.txt"), ("level", Just("o")), ("level", Just("3")), ("output", "file")],  #96 (line in Coconut source)
        ["in.txt", "x", "-v"], [])  #97 (line in Coconut source)
    assert getOpt(RequireOrder(), options, ["-v", "in.txt", "-v"]) == (["verbose",], ["in.txt", "-v"], [])  #100 (line in Coconut source)
    assert getOpt(ReturnInOrder(lambda a: ("arg", a)), options, ["a", "-v", "--", "-c"]) == (  #101 (line in Coconut source)
        [("arg", "a"), "verbose", ("arg", "-c")], [], [])  #102 (line in Coconut source)
    opts, non_opts, errors = getOpt(Permute(), options, ["--verb", "-x", "--ver", "-o"])  #106 (line in Coconut source)
    assert opts == ["verbose",] and non_opts == []  #107 (line in Coconut source)
    assert errors == [  #108 (line in Coconut source)
        "option `--ver' is ambiguous; could be one of:\n  -v  --verbose  chatty output\n      --version  show version\n",  #109 (line in Coconut source)
        "option `-o' requires an argument FILE\n",  #110 (line in Coconut source)
        "unrecognized option `-x'\n"]  #111 (line in Coconut source)
    assert getOpt(Permute(), options, ["--verbose=1",])[2] == ["option `--verbose' doesn't allow an argument\n",]  #113 (line in Coconut source)
    assert getOpt_(Permute(), options, ["-vxv", "--nope"]) == (["verbose", "verbose"], [], ["-x", "--nope"], [])  #114 (line in Coconut source)
    assert usageInfo("Usage: prog [OPTION...] files...", options) == """Usage: prog [OPTION...] files...
  -v       --verbose               chatty output
  -o FILE  --output=FILE           output FILE
  -l[N]    --level[=N], --lev[=N]  level
                                   second line
           --version               show version
"""  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_GetOpt)  #75 (line in Coconut source)


def test_typeable() -> None:  #124 (line in Coconut source)
    from prelude import show  #125 (line in Coconut source)
    from prelude import Just  #125 (line in Coconut source)
    from prelude import nothing  #125 (line in Coconut source)
    from prelude.Data.Typeable import Refl  #126 (line in Coconut source)
    from prelude.Data.Typeable import cast  #126 (line in Coconut source)
    from prelude.Data.Typeable import eqT  #126 (line in Coconut source)
    from prelude.Data.Typeable import funResultTy  #126 (line in Coconut source)
    from prelude.Data.Typeable import splitTyConApp  #126 (line in Coconut source)
    from prelude.Data.Typeable import typeOf  #126 (line in Coconut source)
    from prelude.Data.Typeable import typeRep  #126 (line in Coconut source)
    from prelude.Data.Typeable import typeRepArgs  #126 (line in Coconut source)
    from prelude.Data.Typeable import tyConName  #126 (line in Coconut source)
    from prelude.Data.Typeable import typeRepTyCon  #126 (line in Coconut source)
    assert show(typeOf(1)) == "Integer"  #138 (line in Coconut source)
    assert show(typeOf("ab")) == "[Char]"  #139 (line in Coconut source)
    assert show(typeOf(Just([1, 2]))) == "Maybe [Integer]"  #140 (line in Coconut source)
    assert show(typeOf((1, "a"))) == "(Integer,[Char])"  #141 (line in Coconut source)
    assert typeOf(1) == typeRep(int)  #142 (line in Coconut source)
    assert tyConName(typeRepTyCon(typeOf(Just(1)))) == "Maybe"  #143 (line in Coconut source)
    assert typeRepArgs(typeOf(Just(1))) == [typeRep(int),]  #144 (line in Coconut source)
    assert splitTyConApp(typeOf(Just(1)))[1] == [typeRep(int),]  #145 (line in Coconut source)
    assert cast(int, 3) == Just(3)  #146 (line in Coconut source)
    assert cast(str, 3) == nothing  #147 (line in Coconut source)
    assert eqT(int, int) == Just(Refl())  #148 (line in Coconut source)
    assert eqT(int, str) == nothing  #149 (line in Coconut source)

    def inc(x: int) -> int:  #151 (line in Coconut source)
        return x + 1  #152 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inc, None, lambda: {"int": lambda: int})  #151 (line in Coconut source)


    assert show(typeOf(inc)) == "Integer -> Integer"  #154 (line in Coconut source)
    assert funResultTy(typeOf(inc), typeRep(int)) == Just(typeRep(int))  #155 (line in Coconut source)
    assert funResultTy(typeOf(inc), typeRep(str)) == nothing  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_typeable)  #124 (line in Coconut source)


def test_dynamic() -> None:  #159 (line in Coconut source)
    import pytest  #160 (line in Coconut source)
    from prelude import show  #161 (line in Coconut source)
    from prelude import Just  #161 (line in Coconut source)
    from prelude import nothing  #161 (line in Coconut source)
    from prelude.Control.Exception import ErrorCall  #162 (line in Coconut source)
    from prelude.Data.Dynamic import dynApp  #163 (line in Coconut source)
    from prelude.Data.Dynamic import dynApply  #163 (line in Coconut source)
    from prelude.Data.Dynamic import dynTypeRep  #163 (line in Coconut source)
    from prelude.Data.Dynamic import fromDyn  #163 (line in Coconut source)
    from prelude.Data.Dynamic import fromDynamic  #163 (line in Coconut source)
    from prelude.Data.Dynamic import toDyn  #163 (line in Coconut source)
    from prelude.Data.Typeable import typeRep  #164 (line in Coconut source)

    def inc(x: int) -> int:  #166 (line in Coconut source)
        return x + 1  #167 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inc, None, lambda: {"int": lambda: int})  #166 (line in Coconut source)


    d = toDyn(1)  #169 (line in Coconut source)
    assert show(d) == "<<Integer>>"  #170 (line in Coconut source)
    assert dynTypeRep(d) == typeRep(int)  #171 (line in Coconut source)
    assert fromDynamic(int, d) == Just(1)  #172 (line in Coconut source)
    assert fromDynamic(str, d) == nothing  #173 (line in Coconut source)
    assert fromDyn(d, 0) == 1  #174 (line in Coconut source)
    assert fromDyn(d, "x") == "x"  #175 (line in Coconut source)
    assert (fmap)(_coconut_complex_partial(fromDyn, {1: 0}, 2, ()), dynApply(toDyn(inc), d)) == Just(2)  #176 (line in Coconut source)
    assert dynApply(toDyn(inc), toDyn("s")) == nothing  #177 (line in Coconut source)
    assert fromDyn(dynApp(toDyn(inc), d), 0) == 2  #178 (line in Coconut source)
    with pytest.raises(ErrorCall):  #179 (line in Coconut source)
        dynApp(toDyn(inc), toDyn("s"))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dynamic)  #159 (line in Coconut source)


def test_mfix() -> None:  #183 (line in Coconut source)
    import pytest  #184 (line in Coconut source)
    from prelude import pure  #185 (line in Coconut source)
    from prelude import fmap  #185 (line in Coconut source)
    from prelude.Control.Exception import NonTermination  #186 (line in Coconut source)
    from prelude.Control.Exception import FixIOException  #186 (line in Coconut source)
    from prelude.Control.Monad.Fix import mfix  #187 (line in Coconut source)
    from prelude.Control.Monad.Fix import fixIO  #187 (line in Coconut source)
    from prelude.Control.Monad.Fix import fix  #187 (line in Coconut source)
    from prelude.Control.Monad.State import runState  #188 (line in Coconut source)
    from prelude.Control.Monad.State import State  #188 (line in Coconut source)
    from prelude.Control.Monad.Reader import runReader  #189 (line in Coconut source)
    from prelude.Control.Monad.Reader import ask  #189 (line in Coconut source)
    from prelude.Data.Functor.Identity import Identity  #190 (line in Coconut source)

    assert fix(lambda rec: lambda n: 1 if n == 0 else n * rec()(n - 1))(5) == 120  #192 (line in Coconut source)
    ones = mfix(lambda xs: Just((1, xs)))  #193 (line in Coconut source)
    assert ones.x[0] == 1 and ones.x[1]()[1]()[0] == 1  #194 (line in Coconut source)
    assert mfix(lambda xs: nothing) == nothing  #195 (line in Coconut source)
    knotted = mfix(lambda k: Right(k))  #196 (line in Coconut source)
    assert knotted.x() is knotted.x  #197 (line in Coconut source)
    pairs = mfix(lambda k: [(1, k), (2, k)])  #198 (line in Coconut source)
    assert pairs[0][1]() == (1, pairs[0][1]) and pairs[1][1]()[0] == 2  #199 (line in Coconut source)
    cyclic = unIO(fixIO(lambda k: pure((5, k))))  #200 (line in Coconut source)
    assert cyclic[1]()[0] == 5  #201 (line in Coconut source)
    with pytest.raises(FixIOException):  #202 (line in Coconut source)
        unIO(fixIO(lambda k: pure(k())))  #203 (line in Coconut source)
    with pytest.raises(NonTermination):  #204 (line in Coconut source)
        mfix(lambda k: Just(k()))  #205 (line in Coconut source)
    reader_fn = mfix(lambda k: (lambda r: (r, k)))  #206 (line in Coconut source)
    assert reader_fn(3)[1]()[0] == 3  #207 (line in Coconut source)
    (st_val, st_knot), st_final = runState(mfix(lambda k: State(lambda s: ((s, k), s + 1))), 10)  #208 (line in Coconut source)
    assert st_val == 10 and st_knot()[0] == 10 and st_final == 11  #209 (line in Coconut source)
    rd = runReader(mfix(lambda k: (fmap)(lambda env: (env, k), ask)), 7)  #210 (line in Coconut source)
    assert rd[1]()[0] == 7  #211 (line in Coconut source)
    assert mfix(lambda k: Identity((1, k))).runIdentity[1]()[0] == 1  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mfix)  #183 (line in Coconut source)


def test_natural() -> None:  #215 (line in Coconut source)
    import pytest  #216 (line in Coconut source)
    from prelude import succ  #217 (line in Coconut source)
    from prelude import pred  #217 (line in Coconut source)
    from prelude.Control.Exception import Underflow  #218 (line in Coconut source)
    from prelude.Numeric.Natural import Natural  #219 (line in Coconut source)
    from prelude.Numeric.Natural import minusNaturalMaybe  #219 (line in Coconut source)

    assert Natural(3) + 4 == 7 and (isinstance)(Natural(3) + 4, Natural)  #221 (line in Coconut source)
    assert (isinstance)(Natural(3) * 2, Natural) and Natural(7) // 2 == 3  #222 (line in Coconut source)
    assert show(Natural(12)) == "12"  #223 (line in Coconut source)
    assert minusNaturalMaybe(Natural(2), Natural(3)) == nothing  #224 (line in Coconut source)
    assert minusNaturalMaybe(Natural(5), Natural(3)) == Just(Natural(2))  #225 (line in Coconut source)
    assert succ(Natural(0)) == 1  #226 (line in Coconut source)
    pytest.raises(Underflow, (_coconut_minus), Natural(2), 3)  #227 (line in Coconut source)
    with pytest.raises(Underflow):  #228 (line in Coconut source)
        Natural(-1)  #229 (line in Coconut source)
    with pytest.raises(Underflow):  #230 (line in Coconut source)
        pred(Natural(0))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_natural)  #215 (line in Coconut source)


def test_functor_classes() -> None:  #234 (line in Coconut source)
    from prelude import compare  #235 (line in Coconut source)
    from prelude import lt  #235 (line in Coconut source)
    from prelude import gt  #235 (line in Coconut source)
    from prelude import showsPrec  #235 (line in Coconut source)
    from prelude import Ordering  #235 (line in Coconut source)
    from prelude.base.show import ShowS  #236 (line in Coconut source)
    from prelude.Data.Functor.Classes import liftEq  #237 (line in Coconut source)
    from prelude.Data.Functor.Classes import liftCompare  #237 (line in Coconut source)
    from prelude.Data.Functor.Classes import liftShowsPrec  #237 (line in Coconut source)
    from prelude.Data.Functor.Classes import eq1  #237 (line in Coconut source)
    from prelude.Data.Functor.Classes import compare1  #237 (line in Coconut source)
    from prelude.Data.Functor.Classes import showsPrec1  #237 (line in Coconut source)
    from prelude.Data.Functor.Classes import eq2  #237 (line in Coconut source)
    from prelude.Data.Functor.Classes import compare2  #237 (line in Coconut source)
    from prelude.Data.Functor.Classes import showsPrec2  #237 (line in Coconut source)
    from prelude.Data.Functor.Classes import showsUnaryWith  #237 (line in Coconut source)
    from prelude.Data.Functor.Classes import showsBinaryWith  #237 (line in Coconut source)
    def len_eq(n: int, s: str) -> bool:  #250 (line in Coconut source)
        return n == len(s)  #250 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(len_eq, None, lambda: {"int": lambda: int, "str": lambda: str, "bool": lambda: bool})  #250 (line in Coconut source)


    @_coconut_tco  #251 (line in Coconut source)
    def len_compare(n: int, s: str) -> Ordering:  #251 (line in Coconut source)
        return _coconut_tail_call_of(compare)(n, len(s))  #251 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(len_compare, None, lambda: {"int": lambda: int, "str": lambda: str, "Ordering": lambda: Ordering})  #251 (line in Coconut source)


    @_coconut_tco  #252 (line in Coconut source)
    def times_ten(d: int, x: int) -> ShowS:  #252 (line in Coconut source)
        return _coconut_tail_call_of(showsPrec)(d, x * 10)  #252 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(times_ten, None, lambda: {"int": lambda: int, "ShowS": lambda: ShowS})  #252 (line in Coconut source)


    assert liftEq(len_eq, [1, 2], ["a", "bb"])  #254 (line in Coconut source)
    assert not liftEq(len_eq, [1, 2], ["a", "b"])  #255 (line in Coconut source)
    assert not liftEq((_coconut.operator.eq), [1,], [1, 2])  #256 (line in Coconut source)
    assert liftCompare(len_compare, [3,], ["a", "bb"]) == gt  #257 (line in Coconut source)
    assert liftCompare(compare, [1, 2], [1, 2, 3]) == lt  #258 (line in Coconut source)
    assert compare1(nothing, Just(1)) == lt and compare1(Just(2), Just(1)) == gt  #259 (line in Coconut source)
    assert eq1(Just(1), Just(1)) and not eq1(Just(1), nothing)  #260 (line in Coconut source)
    assert compare1(Left(5), Right(1)) == lt and compare2(Left(1), Left(2)) == lt  #261 (line in Coconut source)
    assert eq2((1, "a"), (1, "a")) and compare2((1, 2), (1, 1)) == gt  #262 (line in Coconut source)
    assert showsPrec1(11, Just(-3))("") == "(Just (-3))"  #263 (line in Coconut source)
    assert showsPrec1(0, "ab")("") == '"ab"'  #264 (line in Coconut source)
    assert showsPrec2(11, Left("x"))("") == '(Left "x")'  #265 (line in Coconut source)
    assert liftShowsPrec(times_ten, lambda xs: lambda s: "list" + s, 11, Just(2))("") == "(Just 20)"  #266 (line in Coconut source)
    assert liftShowsPrec(lambda d, x: showsPrec(d, x), lambda xs: lambda s: "list" + s, 0, [1,])("") == "list"  #267 (line in Coconut source)
    assert showsUnaryWith(showsPrec, "Just", 11, 3)("") == "(Just 3)"  #268 (line in Coconut source)
    assert showsBinaryWith(showsPrec, showsPrec, "Pair", 0, 1, Just(2))("") == "Pair 1 (Just 2)"  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_functor_classes)  #234 (line in Coconut source)


def test_coerce() -> None:  #272 (line in Coconut source)
    from prelude import Either  #273 (line in Coconut source)
    from prelude.Data.Coerce import coerce  #274 (line in Coconut source)
    from prelude.Data.Monoid import Product  #275 (line in Coconut source)
    from prelude.Data.Monoid import First  #275 (line in Coconut source)
    from prelude.Data.Monoid import Endo  #275 (line in Coconut source)
    from prelude.Data.Monoid import appEndo  #275 (line in Coconut source)
    from prelude.Data.Ord import Down  #276 (line in Coconut source)
    from prelude.Data.Functor.Identity import Identity  #277 (line in Coconut source)

    assert coerce(Sum[int], 3) == Sum(3) and coerce(Sum, 3) == Sum(3)  #279 (line in Coconut source)
    assert coerce(int, Sum(3)) == 3 and coerce(int, Identity(Sum(5))) == 5  #280 (line in Coconut source)
    assert coerce(T.List[Sum[int]], [1, 2]) == [Sum(1), Sum(2)]  #281 (line in Coconut source)
    assert coerce(T.Sequence[int], [Sum(1),]) == [1,]  #282 (line in Coconut source)
    assert coerce(T.Tuple[int, Sum[int]], (1, 2)) == (1, Sum(2))  #283 (line in Coconut source)
    assert coerce(Maybe[Product[int]], Just(4)) == Just(Product(4))  #284 (line in Coconut source)
    assert coerce(Either[Sum[int], str], Left(1)) == Left(Sum(1))  #285 (line in Coconut source)
    assert coerce(Either[Sum[int], Sum[int]], Right(1)) == Right(Sum(1))  #286 (line in Coconut source)
    assert coerce(First[int], Just(1)) == First(Just(1))  #287 (line in Coconut source)
    assert coerce(T.Dict[str, Sum[int]], {"a": 1}) == {"a": Sum(1)}  #288 (line in Coconut source)
    assert coerce(Identity[Sum[int]], 5) == Identity(Sum(5))  #289 (line in Coconut source)
    assert coerce(Down[int], 3) == Down(3)  #290 (line in Coconut source)

    def inc(x: int) -> int:  #292 (line in Coconut source)
        return x + 1  #293 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inc, None, lambda: {"int": lambda: int})  #292 (line in Coconut source)


    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[Sum[int]], Sum[int]]  #295 (line in Coconut source)
    assert coerce(_coconut.Annotated['_coconut.typing.Callable[[Sum[int]], Sum[int]]', _coconut_type_expr_0], inc)(Sum(1)) == Sum(2)  #295 (line in Coconut source)
    assert appEndo(coerce(Endo[int], inc))(1) == 2  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_coerce)  #272 (line in Coconut source)


def test_qsem() -> None:  #299 (line in Coconut source)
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
    (  #322 (line in Coconut source)
        (consume)(  #325 (line in Coconut source)
        (map)(((lambda _coconut_obj: _coconut_obj.start()) if TYPE_CHECKING else _coconut.operator.methodcaller("start")), threads)))  #324 (line in Coconut source)
    (  #327 (line in Coconut source)
        (consume)(  #330 (line in Coconut source)
        (map)(((lambda _coconut_obj: _coconut_obj.join()) if TYPE_CHECKING else _coconut.operator.methodcaller("join")), threads)))  #329 (line in Coconut source)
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


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_qsem)  #299 (line in Coconut source)


def test_foldable1() -> None:  #347 (line in Coconut source)
    import pytest  #348 (line in Coconut source)
    from prelude.Control.Exception import ErrorCall  #349 (line in Coconut source)
    from prelude.Data.Semigroup import Max  #350 (line in Coconut source)
    from prelude.Data.List.NonEmpty import NonEmpty  #351 (line in Coconut source)
    from prelude.Data.Foldable1 import fold1  #352 (line in Coconut source)
    from prelude.Data.Foldable1 import foldMap1  #352 (line in Coconut source)
    from prelude.Data.Foldable1 import toNonEmpty  #352 (line in Coconut source)
    from prelude.Data.Foldable1 import head  #352 (line in Coconut source)
    from prelude.Data.Foldable1 import last  #352 (line in Coconut source)
    from prelude.Data.Foldable1 import maximum  #352 (line in Coconut source)
    from prelude.Data.Foldable1 import foldrMap1  #352 (line in Coconut source)
    from prelude.Data.Foldable1 import foldlMap1  #352 (line in Coconut source)
    from prelude.Data.Foldable1 import intercalate1  #352 (line in Coconut source)
    from prelude.Data.Foldable1 import foldlM1  #352 (line in Coconut source)
    from prelude.Data.Foldable1 import foldrM1  #352 (line in Coconut source)
    assert fold1([Sum(1), Sum(2)]) == Sum(3)  #365 (line in Coconut source)
    assert foldMap1(Max, [3, 1, 2]) == Max(3)  #366 (line in Coconut source)
    assert toNonEmpty((1, 2, 3)) == NonEmpty(1, [2, 3])  #367 (line in Coconut source)
    assert head(Just(5)) == 5 and last([1, 2, 3]) == 3  #368 (line in Coconut source)
    assert maximum({1: "b", 2: "a"}) == "b"  #369 (line in Coconut source)
    assert foldrMap1(str, lambda x, acc: f"({x}+{acc})", [1, 2, 3]) == "(1+(2+3))"  #370 (line in Coconut source)
    assert foldlMap1(str, lambda acc, x: f"({acc}+{x})", [1, 2, 3]) == "((1+2)+3)"  #371 (line in Coconut source)
    assert intercalate1(", ", ["a", "b", "c"]) == "a, b, c"  #372 (line in Coconut source)
    assert foldlM1(lambda a, b: Just(a - b), [10, 1, 2]) == Just(7)  #373 (line in Coconut source)
    assert foldrM1(lambda a, b: Just(a - b), [10, 1, 2]) == Just(11)  #374 (line in Coconut source)
    with pytest.raises(ErrorCall):  #375 (line in Coconut source)
        head([])  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_foldable1)  #347 (line in Coconut source)


def test_category_and_fail() -> None:  #379 (line in Coconut source)
    from prelude import bind  #380 (line in Coconut source)
    from prelude.Control.Category import andThen  #381 (line in Coconut source)
    from prelude.Control.Category import dot  #381 (line in Coconut source)
    from prelude.Control.Category import id  #381 (line in Coconut source)
    from prelude.Control.Monad.Fail import fail  #382 (line in Coconut source)

    assert bind(Just(1), lambda _: fail("no")) == nothing  #384 (line in Coconut source)
    def inc(x: int) -> int:  #385 (line in Coconut source)
        return x + 1  #385 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inc, None, lambda: {"int": lambda: int})  #385 (line in Coconut source)


    assert andThen(inc, str)(1) == "2" and dot(str, inc)(1) == "2" and id(3) == 3  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_category_and_fail)  #379 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #390 (line in Coconut source)
if TYPE_CHECKING:  #390 (line in Coconut source)
    _Pair = _coconut.TypeAliasType("_Pair", '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #390 (line in Coconut source)
else:  #390 (line in Coconut source)
    _Pair = _coconut_type_alias('_Pair', '(_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0])', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #390 (line in Coconut source)

if TYPE_CHECKING:  #391 (line in Coconut source)
    _Mixed = _coconut.TypeAliasType("_Mixed", '(_coconut.typing.Tuple[int, Sum[int]])')  # type: _coconut.typing.TypeAlias  #391 (line in Coconut source)
else:  #391 (line in Coconut source)
    _Mixed = _coconut_type_alias('_Mixed', '(_coconut.typing.Tuple[int, Sum[int]])', _coconut.globals())  #391 (line in Coconut source)



def test_type_aliases_as_types() -> None:  #394 (line in Coconut source)
    from prelude.util import unalias  #395 (line in Coconut source)
    from prelude.util import type_parts  #395 (line in Coconut source)
    from prelude.Data.Coerce import coerce  #396 (line in Coconut source)
    from prelude.Data.Typeable import typeRep  #397 (line in Coconut source)
    from prelude.Data.Typeable import cast  #397 (line in Coconut source)
    from prelude.System.Random import random  #398 (line in Coconut source)
    from prelude.System.Random import mkStdGen  #398 (line in Coconut source)
    from prelude.Data.Aeson import decode  #399 (line in Coconut source)

    def inc(x: int) -> int:  #401 (line in Coconut source)
        return x + 1  #401 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(inc, None, lambda: {"int": lambda: int})  #401 (line in Coconut source)


    assert unalias(_Pair[int]) == T.Tuple[int, int] and unalias(int) is int  #403 (line in Coconut source)
    assert type_parts(Maybe[int]) == (Maybe, (int,))  #404 (line in Coconut source)
    assert coerce(_Mixed, (1, 2)) == (1, Sum(2))  #405 (line in Coconut source)
    assert coerce(_Pair[Sum[int]], (1, 2)) == (Sum(1), Sum(2))  #406 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], Sum[int]]  #407 (line in Coconut source)
    assert coerce(_coconut.Annotated['_coconut.typing.Callable[[int], Sum[int]]', _coconut_type_expr_1], inc)(1) == Sum(2)  #407 (line in Coconut source)
    assert show(typeRep(_Mixed)) == "(Integer,Sum Integer)"  #408 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Callable[[int], Sum[int]]  #409 (line in Coconut source)
    assert show(typeRep(_coconut.Annotated['_coconut.typing.Callable[[int], Sum[int]]', _coconut_type_expr_2])) == "Integer -> Sum Integer"  #409 (line in Coconut source)
    assert cast(_Pair[int], (1, 2)) == Just((1, 2))  #410 (line in Coconut source)
    assert (isinstance)(random(_Pair[bool], mkStdGen(1))[0], tuple)  #411 (line in Coconut source)
    assert decode(Maybe[int], "3") == Just(Just(3))  #412 (line in Coconut source)
    assert decode(_Pair[int], "[1,2]") == Just((1, 2))  #413 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_type_aliases_as_types)  #394 (line in Coconut source)
