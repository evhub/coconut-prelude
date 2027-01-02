#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf85b65c3

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Test/Tasty/Golden/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Tasty.Golden: tests that compare a program's output with a file that has the right output,
the golden file (the tasty-golden package).

    main = findByExtension([".md"], "tests/pages") `bind` (paths => defaultMain(testGroup("render", [
        goldenVsString(takeBaseName(path), replaceExtension(path, ".html"), fmap(render, readFile(path)))
        for path in paths
    ])))

A golden file that doesn't exist yet is made, by the first run. After a change that's meant to
change the output, run the tests with --accept to write it to the golden files, and look at what
changed with version control. (--accept is for all of the tests that run, so choose them with -p.)

To show how two files differ, give goldenVsFileDiff or goldenVsStringDiff a function that makes a
command from their names, such as (ref, new) => ["diff", "-u", ref, new].
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)
import errno as _errno  #19 (line in Coconut source)
import os as _os  #20 (line in Coconut source)

from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.classes import bind  #22 (line in Coconut source)
from prelude.base.classes import pure  #22 (line in Coconut source)
from prelude.base.io import IO  #23 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Nothing  #24 (line in Coconut source)
from prelude.base.types import Unit  #24 (line in Coconut source)
from prelude.base.types import error  #24 (line in Coconut source)
from prelude.Control.Monad.Extra import concatMapM  #25 (line in Coconut source)
from prelude.Control.Monad.Extra import ifM  #25 (line in Coconut source)
from prelude.Data.ByteString import readFile  #26 (line in Coconut source)
from prelude.Data.ByteString import writeFile  #26 (line in Coconut source)
from prelude.System.Directory import createDirectoryIfMissing  #27 (line in Coconut source)
from prelude.System.Directory import doesDirectoryExist  #27 (line in Coconut source)
from prelude.System.Directory import doesFileExist  #27 (line in Coconut source)
from prelude.System.Directory import listDirectory  #27 (line in Coconut source)
from prelude.System.Directory import removeFile  #27 (line in Coconut source)
from prelude.System.Exit import ExitCode  #34 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #34 (line in Coconut source)
from prelude.System.FilePath import takeBaseName  #35 (line in Coconut source)
from prelude.System.FilePath import takeDirectory  #35 (line in Coconut source)
from prelude.System.FilePath import takeExtension  #35 (line in Coconut source)
from prelude.System.IO.Temp import withSystemTempFile  #36 (line in Coconut source)
from prelude.System.Process.Typed import closed  #37 (line in Coconut source)
from prelude.System.Process.Typed import proc  #37 (line in Coconut source)
from prelude.System.Process.Typed import readProcessStdout  #37 (line in Coconut source)
from prelude.System.Process.Typed import setStdin  #37 (line in Coconut source)
from prelude.Test.Tasty import askOption  #38 (line in Coconut source)
from prelude.Test.Tasty.Golden.Advanced import goldenTest  #39 (line in Coconut source)
from prelude.Test.Tasty.Golden.Advanced import goldenTest2  #39 (line in Coconut source)
from prelude.Test.Tasty.Golden.Internal import AcceptTests  #40 (line in Coconut source)
from prelude.Test.Tasty.Golden.Internal import Always  #40 (line in Coconut source)
from prelude.Test.Tasty.Golden.Internal import DeleteOutputFile  #40 (line in Coconut source)
from prelude.Test.Tasty.Golden.Internal import Never  #40 (line in Coconut source)
from prelude.Test.Tasty.Golden.Internal import NoCreateFile  #40 (line in Coconut source)
from prelude.Test.Tasty.Golden.Internal import OnPass  #40 (line in Coconut source)
from prelude.Test.Tasty.Golden.Internal import SizeCutoff  #40 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestName  #43 (line in Coconut source)
from prelude.Test.Tasty.Providers import TestTree  #43 (line in Coconut source)

if TYPE_CHECKING:  #45 (line in Coconut source)
    DiffCommand = _coconut.TypeAliasType("DiffCommand", '_coconut.typing.Callable[[str, str], _coconut.typing.Sequence[str]]')  # type: _coconut.typing.TypeAlias  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    DiffCommand = _coconut_type_alias('DiffCommand', '_coconut.typing.Callable[[str, str], _coconut.typing.Sequence[str]]', _coconut.globals())  #45 (line in Coconut source)



@_coconut_tco  #48 (line in Coconut source)
def _differ(message: str, golden: bytes, new: bytes) -> IO[Maybe[str]]:  #48 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(Nothing() if golden == new else Just(message))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_differ)  #48 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def goldenVsFile(name: TestName, ref: str, new: str, action: IO[T.Any]) -> TestTree:  #52 (line in Coconut source)
    """
    goldenVsFile :: TestName -> FilePath -> FilePath -> IO () -> TestTree
    -- that the action writes a file, new, that's the same as ref
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(goldenTest2)(  #57 (line in Coconut source)
        name,  #58 (line in Coconut source)
        readFile(ref),  #59 (line in Coconut source)
        (bind)(action, (lambda _: readFile(new))),  #60 (line in Coconut source)
        _coconut_partial(_differ, f"Files '{ref}' and '{new}' differ"),  #61 (line in Coconut source)
        _coconut_partial(createDirectoriesAndWriteFile, ref),  #62 (line in Coconut source)
        removeFile(new))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(goldenVsFile)  #52 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def goldenVsString(name: TestName, ref: str, action: _coconut.typing.Union[IO[bytes], IO[str]]) -> TestTree:  #67 (line in Coconut source)
    """
    goldenVsString :: TestName -> FilePath -> IO ByteString -> TestTree
    -- that the action gives what's in ref (as UTF-8, if it's a str)
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(askOption)(SizeCutoff, lambda cutoff: goldenTest(  #72 (line in Coconut source)
        name,  #73 (line in Coconut source)
        readFile(ref),  #74 (line in Coconut source)
        fmap(_encoded, action),  #75 (line in Coconut source)
        lambda golden, new: _differ(  #76 (line in Coconut source)
            f"Test output was different from '{ref}'. It was:\n" + _shown(  #77 (line in Coconut source)
                truncateLargeOutput(cutoff, new)),  #78 (line in Coconut source)
            golden,  #80 (line in Coconut source)
            new),  #81 (line in Coconut source)
        _coconut_partial(createDirectoriesAndWriteFile, ref)))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(goldenVsString)  #67 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def goldenVsFileDiff(  #87 (line in Coconut source)
    name: TestName,  #88 (line in Coconut source)
    command: DiffCommand,  #89 (line in Coconut source)
    ref: str,  #90 (line in Coconut source)
    new: str,  #91 (line in Coconut source)
    action: IO[T.Any]  #92 (line in Coconut source)
    ) -> TestTree:  #93 (line in Coconut source)
    """
    goldenVsFileDiff :: TestName -> (FilePath -> FilePath -> [String]) -> FilePath -> FilePath -> IO () -> TestTree
    -- goldenVsFile, with a command that compares the files. They're the
    --  same if it succeeds, and otherwise its output is shown
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(askOption)(SizeCutoff, lambda cutoff: goldenTest2(  #99 (line in Coconut source)
        name,  #100 (line in Coconut source)
        ifM(doesFileExist(ref), pure(()), IO(lambda: _missing(ref))),  #101 (line in Coconut source)
        fmap(const(()), action),  #102 (line in Coconut source)
        lambda _golden, _new: _run_diff(command(ref, new), cutoff),  #103 (line in Coconut source)
        lambda _: (bind)(readFile(new), _coconut_partial(createDirectoriesAndWriteFile, ref)),  #104 (line in Coconut source)
        removeFile(new)))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(goldenVsFileDiff)  #87 (line in Coconut source)


def _missing(path: str) -> T.Any:  #109 (line in Coconut source)
    raise FileNotFoundError(_errno.ENOENT, _os.strerror(_errno.ENOENT), path)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_missing)  #109 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def goldenVsStringDiff(  #113 (line in Coconut source)
    name: TestName,  #114 (line in Coconut source)
    command: DiffCommand,  #115 (line in Coconut source)
    ref: str,  #116 (line in Coconut source)
    action: _coconut.typing.Union[IO[bytes], IO[str]]  #117 (line in Coconut source)
    ) -> TestTree:  #118 (line in Coconut source)
    """
    goldenVsStringDiff :: TestName -> (FilePath -> FilePath -> [String]) -> FilePath -> IO ByteString -> TestTree
    -- goldenVsString, with a command that compares the golden file with a
    --  temporary one
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(askOption)(SizeCutoff, lambda cutoff: goldenTest(  #124 (line in Coconut source)
        name,  #125 (line in Coconut source)
        readFile(ref),  #126 (line in Coconut source)
        fmap(_encoded, action),  #127 (line in Coconut source)
        lambda _, new: withSystemTempFile(takeBaseName(ref) + ".actual", lambda path, handle:  #128 (line in Coconut source)
            ((fmap)(_coconut_lambda_partial(fmap,  #131 (line in Coconut source)
                lambda out: f"Test output was different from '{ref}'. Output of {list(command(ref, path))}:\n{out}"),  #132 (line in Coconut source)
            (bind)(  #130 (line in Coconut source)
            IO(lambda: _write(handle, new)),  #129 (line in Coconut source)
            (lambda _done: _run_diff(command(ref, path), cutoff)))))),  #130 (line in Coconut source)
        _coconut_partial(createDirectoriesAndWriteFile, ref)))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(goldenVsStringDiff)  #113 (line in Coconut source)


def _write(handle: T.Any, contents: bytes) -> Unit:  #139 (line in Coconut source)
    handle.buffer.write(contents)  #140 (line in Coconut source)
    handle.flush()  #141 (line in Coconut source)
    return ()  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #139 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _run_diff(command: _coconut.typing.Sequence[str], cutoff: SizeCutoff) -> IO[Maybe[str]]:  #145 (line in Coconut source)
    """A command's output, if it failed."""  #146 (line in Coconut source)
    if TYPE_CHECKING:  #147 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_output(code, truncateLargeOutput(cutoff, out))) for [code, out] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #148 (line in Coconut source)
    else:  #147 (line in Coconut source)
        @_coconut_tco  #147 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #147 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_match_set_name_code = _coconut.unmatched  #147 (line in Coconut source)
                _coconut_match_set_name_out = _coconut.unmatched  #147 (line in Coconut source)
                code = _coconut.unmatched  #148 (line in Coconut source)
                out = _coconut.unmatched  #148 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #147 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((code, out))', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #147 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #147 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((code, out))', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)
            _coconut_match_set_name_code = _coconut_match_temp_0[0]  #147 (line in Coconut source)
            _coconut_match_set_name_out = _coconut_match_temp_0[1]  #147 (line in Coconut source)
            if _coconut_match_kwargs:  #147 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((code, out))', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)
            code = _coconut_match_set_name_code  #147 (line in Coconut source)
            out = _coconut_match_set_name_out  #147 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #147 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((code, out))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #147 (line in Coconut source)
            return _coconut_tail_call_of(_output)(code, truncateLargeOutput(cutoff, out))  #148 (line in Coconut source)

    if command:  #149 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(  #147 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(_output(code, truncateLargeOutput(cutoff, out))) for [code, out] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #148 (line in Coconut source)
            readProcessStdout(setStdin(closed, proc(command[0], command[1:]))))  #147 (line in Coconut source)
    return _coconut_tail_call_of(error)("tasty-golden: empty diff command")  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_diff)  #145 (line in Coconut source)


if TYPE_CHECKING:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def _output(code: ExitCode, out: bytes) -> Maybe[str]:  #152 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ExitSuccess, 'ExitSuccess', 0)  # type: _coconut_matched_fields  #154 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(ExitSuccess, _coconut.typing.cast(ExitSuccess, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #154 (line in Coconut source)
        if _coconut.is_instance(code, _coconut_case_instance_0):  #154 (line in Coconut source)
            return Nothing()  #154 (line in Coconut source)
        return Just(_shown(out))  #155 (line in Coconut source)


else:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    @_coconut_match_params('1 code, out', {"code": 'ExitCode', "out": 'bytes', "return": 'Maybe[str]'})  #152 (line in Coconut source)
    def _output(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #152 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        if not _coconut_match_check_0:  #154 (line in Coconut source)
            if _coconut_match_args_len == 2:  #154 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, ExitSuccess if TYPE_CHECKING or _coconut_type(ExitSuccess) is _coconut_type else _coconut_checkable(ExitSuccess)):  #154 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, ExitSuccess, 'ExitSuccess', 0)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_0 = True  #154 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #154 (line in Coconut source)
                        _coconut_match_check_0 = None  #154 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, ExitSuccess, 'ExitSuccess', 0, ())  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)

                return _coconut_tail_call_of(Nothing)()  #154 (line in Coconut source)

        if not _coconut_match_check_0:  #155 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("out" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("out")  #155 (line in Coconut source)
                _coconut_match_set_name_out = _coconut_match_temp_3  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)
                out = _coconut_match_set_name_out  #155 (line in Coconut source)

                return _coconut_tail_call_of(Just)(_shown(out))  #155 (line in Coconut source)



        if not _coconut_match_check_0:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _output', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #152 (line in Coconut source)




@_coconut_tco  #158 (line in Coconut source)
def _encoded(text: _coconut.typing.Union[bytes, str]) -> bytes:  #158 (line in Coconut source)
    if (_coconut.isinstance)(text, str):  #159 (line in Coconut source)
        return _coconut_tail_call_of(text.encode)()  #159 (line in Coconut source)
    return text  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded)  #158 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def _shown(text: bytes) -> str:  #163 (line in Coconut source)
    return _coconut_tail_call_of(text.decode)("utf-8", "replace")  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #163 (line in Coconut source)


def truncateLargeOutput(cutoff: SizeCutoff, text: bytes) -> bytes:  #166 (line in Coconut source)
    """
    truncateLargeOutput :: SizeCutoff -> ByteString -> ByteString
    """  #169 (line in Coconut source)
    return text if len(text) <= cutoff.getSizeCutoff else (  #170 (line in Coconut source)
        text[:cutoff.getSizeCutoff]  #171 (line in Coconut source)
        + b"<truncated>\nUse --accept or increase --size-cutoff to see full output.")  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(truncateLargeOutput)  #166 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def writeBinaryFile(path: str, text: str) -> IO[Unit]:  #176 (line in Coconut source)
    """
    writeBinaryFile :: FilePath -> String -> IO ()
    -- without changing the ends of lines, on any system. Each character is
    --  a byte (use Data.ByteString's writeFile for others)
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(writeFile)(path, text.encode("latin-1"))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeBinaryFile)  #176 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def findByExtension(extensions: _coconut.typing.Iterable[str], directory: str) -> IO[T.List[str]]:  #185 (line in Coconut source)
    """
    findByExtension :: [FilePath] -> FilePath -> IO [FilePath]
    -- the files in a directory, and those in it, whose names end in one of
    --  these, as in [".txt", ".md"], in order
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of((bind))(listDirectory(directory),  #191 (line in Coconut source)
        (lambda names: concatMapM(  #192 (line in Coconut source)
            lambda name: _found(frozenset(extensions), f"{directory}/{name}"), sorted(names))))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findByExtension)  #185 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def _found(extensions: frozenset[str], path: str) -> IO[T.List[str]]:  #198 (line in Coconut source)
    return _coconut_tail_call_of(ifM)(  #199 (line in Coconut source)
        doesDirectoryExist(path),  #200 (line in Coconut source)
        findByExtension(extensions, path),  #201 (line in Coconut source)
        pure([path,] if takeExtension(path) in extensions else []))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #198 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def createDirectoriesAndWriteFile(path: str, contents: bytes) -> IO[Unit]:  #206 (line in Coconut source)
    """
    createDirectoriesAndWriteFile :: FilePath -> ByteString -> IO ()
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of((bind))(createDirectoryIfMissing(True, takeDirectory(path)),  #210 (line in Coconut source)
        (lambda _: writeFile(path, contents)))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createDirectoriesAndWriteFile)  #206 (line in Coconut source)


__all__ = [  #215 (line in Coconut source)
    "goldenTest",  #216 (line in Coconut source)
    "goldenTest2",  #217 (line in Coconut source)
    "AcceptTests",  #218 (line in Coconut source)
    "Always",  #219 (line in Coconut source)
    "DeleteOutputFile",  #220 (line in Coconut source)
    "Never",  #221 (line in Coconut source)
    "NoCreateFile",  #222 (line in Coconut source)
    "OnPass",  #223 (line in Coconut source)
    "SizeCutoff",  #224 (line in Coconut source)
    "goldenVsFile",  #225 (line in Coconut source)
    "goldenVsString",  #226 (line in Coconut source)
    "goldenVsFileDiff",  #227 (line in Coconut source)
    "goldenVsStringDiff",  #228 (line in Coconut source)
    "truncateLargeOutput",  #229 (line in Coconut source)
    "writeBinaryFile",  #230 (line in Coconut source)
    "findByExtension",  #231 (line in Coconut source)
    "createDirectoriesAndWriteFile",  #232 (line in Coconut source)
    "DiffCommand"]  #233 (line in Coconut source)
