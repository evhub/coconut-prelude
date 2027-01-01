#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xde6120dc

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Yesod/EmbeddedStatic/Generators.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.EmbeddedStatic.Generators: what an embedded static subsite can be made
of. A generator of your own is an IO action that gives Entries.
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



import os as _os  #6 (line in Coconut source)

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.foldable import mapM  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import putStrLn  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import error  #11 (line in Coconut source)
from prelude.Control.Exception import try_  #12 (line in Coconut source)
from prelude.Data.ByteString import readFile  #13 (line in Coconut source)
from prelude.Network.Mime import defaultMimeLookup  #14 (line in Coconut source)
from prelude.System.Directory import findExecutable  #15 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #16 (line in Coconut source)
from prelude.System.Process.Typed import proc  #17 (line in Coconut source)
from prelude.System.Process.Typed import readProcessStdout  #17 (line in Coconut source)
from prelude.System.Process.Typed import setStdin  #17 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Types import Entry  #18 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Types import Generator  #18 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic.Types import Location  #18 (line in Coconut source)
from prelude.Yesod.Static import nameOfFile  #19 (line in Coconut source)


#: -- changes contents, such as to make them smaller
if TYPE_CHECKING:  #23 (line in Coconut source)
    Process = _coconut.TypeAliasType("Process", '_coconut.typing.Callable[[bytes], IO[bytes]]')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    Process = _coconut_type_alias('Process', '_coconut.typing.Callable[[bytes], IO[bytes]]', _coconut.globals())  #23 (line in Coconut source)



@_coconut_tco  #26 (line in Coconut source)
def embedFile(path: str) -> Generator:  #26 (line in Coconut source)
    """
    embedFile :: FilePath -> Generator
    -- a file, at its own path
    """  #30 (line in Coconut source)
    return _coconut_tail_call_of(embedFileAt)(path, path)  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedFile)  #26 (line in Coconut source)


@_coconut_tco  #34 (line in Coconut source)
def embedFileAt(location: Location, path: str) -> Generator:  #34 (line in Coconut source)
    """
    embedFileAt :: Location -> FilePath -> Generator
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)([Entry(  #38 (line in Coconut source)
        ebName=Just(pathToName(location)),  #39 (line in Coconut source)
        ebLocation=location,  #40 (line in Coconut source)
        ebMimeType=defaultMimeLookup(path),  #41 (line in Coconut source)
        ebProductionContent=readFile(path),  #42 (line in Coconut source)
        ebDevelReload=readFile(path)),])  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedFileAt)  #34 (line in Coconut source)


def _contents_of(prefix: Location, folder: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[Location, str])]:  #47 (line in Coconut source)
    return [found  #48 (line in Coconut source)
        for name in sorted(_os.listdir(folder))  #49 (line in Coconut source)
        for path in [_os.path.join(folder, name),]  #50 (line in Coconut source)
        for location in [f"{prefix}/{name}" if prefix else name,]  #51 (line in Coconut source)
        for found in (  #52 (line in Coconut source)
            _contents_of(location, path) if _os.path.isdir(path) else [(location, path),])]  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents_of)  #47 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def embedDir(folder: str) -> Generator:  #58 (line in Coconut source)
    """
    embedDir :: FilePath -> Generator
    -- all of a folder's files, at their paths inside it
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(embedDirAt)("", folder)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedDir)  #58 (line in Coconut source)


@do  #66 (line in Coconut source)
@_coconut_lazy_annotated  #67 (line in Coconut source)
async def embedDirAt(location: Location, folder: str) -> Generator:  #67 (line in Coconut source)
    """
    embedDirAt :: Location -> FilePath -> Generator
    """  #70 (line in Coconut source)
    files = await IO(lambda: _contents_of(location, folder))  #71 (line in Coconut source)
    if TYPE_CHECKING:  #72 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(embedFileAt(place, path)) for [place, path] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #72 (line in Coconut source)
    else:  #72 (line in Coconut source)
        @_coconut_tco  #72 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #72 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_match_set_name_place = _coconut.unmatched  #72 (line in Coconut source)
                _coconut_match_set_name_path = _coconut.unmatched  #72 (line in Coconut source)
                place = _coconut.unmatched  #72 (line in Coconut source)
                path = _coconut.unmatched  #72 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #72 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((place, path))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #72 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #72 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((place, path))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
            _coconut_match_set_name_place = _coconut_match_temp_0[0]  #72 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_0[1]  #72 (line in Coconut source)
            if _coconut_match_kwargs:  #72 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((place, path))', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
            place = _coconut_match_set_name_place  #72 (line in Coconut source)
            path = _coconut_match_set_name_path  #72 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #72 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((place, path))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #72 (line in Coconut source)
            return _coconut_tail_call_of(embedFileAt)(place, path)  #72 (line in Coconut source)

    entries = await mapM((((lambda _coconut_lambda_arg_0: ([(embedFileAt(place, path)) for [place, path] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), files)  #72 (line in Coconut source)
    return IO.__pure__([entry for found in entries for entry in found])  #73 (line in Coconut source)



@_coconut_tco  #76 (line in Coconut source)
def concatFiles(location: Location, paths: _coconut.typing.Sequence[str]) -> Generator:  #76 (line in Coconut source)
    """
    concatFiles :: Location -> [FilePath] -> Generator
    -- several files in one
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(concatFilesWith)(location, IO.__pure__, paths)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatFiles)  #76 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def concatFilesWith(location: Location, process: Process, paths: _coconut.typing.Sequence[str]) -> Generator:  #84 (line in Coconut source)
    """
    concatFilesWith :: Location -> (ByteString -> IO ByteString) -> [FilePath] -> Generator
    -- several files in one, with something done to it, but not in development

    concatFilesWith("js/all.js", uglifyJs, ["js/jquery.js", "js/site.js"])
    """  #90 (line in Coconut source)
    _coconut_where_together_0 = mapM(readFile, paths).__fmap__(b"".join)  #98 (line in Coconut source)

    @do  #100 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "bytes": lambda: not TYPE_CHECKING and bytes})  #101 (line in Coconut source)
    async def _coconut_where_load_0() -> IO[bytes]:  #101 (line in Coconut source)
        await putStrLn(f"Creating {location}")  #102 (line in Coconut source)
        return _coconut_where_together_0.__bind__(process)  #103 (line in Coconut source)


    # Programs that make files smaller:



    return _coconut_tail_call_of(IO.__pure__)([Entry(  #91 (line in Coconut source)
        ebName=Just(pathToName(location)),  #92 (line in Coconut source)
        ebLocation=location,  #93 (line in Coconut source)
        ebMimeType=defaultMimeLookup(location),  #94 (line in Coconut source)
        ebProductionContent=_coconut_where_load_0(),  #95 (line in Coconut source)
        ebDevelReload=_coconut_where_together_0),])  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatFilesWith)  #84 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def uglifyJs(contents: bytes) -> IO[bytes]:  #109 (line in Coconut source)
    """
    uglifyJs :: ByteString -> IO ByteString
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(compressTool)("uglifyjs", ["-", "-m", "-c"], contents)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uglifyJs)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def yuiJavascript(contents: bytes) -> IO[bytes]:  #116 (line in Coconut source)
    """
    yuiJavascript :: ByteString -> IO ByteString
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(compressTool)("yuicompressor", ["--type", "js"], contents)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yuiJavascript)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def yuiCSS(contents: bytes) -> IO[bytes]:  #123 (line in Coconut source)
    """
    yuiCSS :: ByteString -> IO ByteString
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(compressTool)("yuicompressor", ["--type", "css"], contents)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yuiCSS)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def closureJs(contents: bytes) -> IO[bytes]:  #130 (line in Coconut source)
    """
    closureJs :: ByteString -> IO ByteString
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(compressTool)("closure", [], contents)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(closureJs)  #130 (line in Coconut source)


@do  #137 (line in Coconut source)
@_coconut_lazy_annotated  #138 (line in Coconut source)
async def compressTool(program: str, options: _coconut.typing.Sequence[str], contents: bytes) -> IO[bytes]:  #138 (line in Coconut source)
    """
    compressTool :: FilePath -> [String] -> ByteString -> IO ByteString
    -- what a program writes when it reads the contents
    """  #142 (line in Coconut source)
    found = await findExecutable(program)  #143 (line in Coconut source)
    if not (isinstance)(found, Just):  #144 (line in Coconut source)
        error(f"Unable to find {program}")  #145 (line in Coconut source)
    code, compressed = await readProcessStdout(  #146 (line in Coconut source)
        (setStdin)(contents, proc(program, options)))  #147 (line in Coconut source)
    if code != ExitSuccess():  #149 (line in Coconut source)
        error(f"compressTool: compression failed with {program}")  #150 (line in Coconut source)
    await putStrLn(f"Compressed successfully with {program}")  #151 (line in Coconut source)
    return IO.__pure__(compressed)  #152 (line in Coconut source)



@_coconut_tco  #155 (line in Coconut source)
def tryCompressTools(processes: _coconut.typing.Sequence[Process], contents: bytes) -> IO[bytes]:  #155 (line in Coconut source)
    """
    tryCompressTools :: [ByteString -> IO ByteString] -> ByteString -> IO ByteString
    -- the first of these that works, or just the contents if none do
    """  #159 (line in Coconut source)
    @do  #161 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "IO": lambda: not TYPE_CHECKING and IO, "bytes": lambda: not TYPE_CHECKING and bytes})  #162 (line in Coconut source)
    async def _coconut_where_attempt_0(process: Process) -> IO[bytes]:  #162 (line in Coconut source)
        result = await try_(process(contents))  #163 (line in Coconut source)
        _coconut_case_match_to_0 = result  #164 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #165 (line in Coconut source)
        if TYPE_CHECKING:  #165 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #165 (line in Coconut source)
            _coconut_match_set_name_compressed = _coconut.unmatched  #165 (line in Coconut source)
            compressed = _coconut.unmatched  #165 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #165 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #165 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #165 (line in Coconut source)
                _coconut_match_set_name_compressed = _coconut_match_temp_1[0]  #165 (line in Coconut source)
                _coconut_case_match_check_0 = True  #165 (line in Coconut source)
        if _coconut_case_match_check_0:  #165 (line in Coconut source)
            compressed = _coconut_match_set_name_compressed  #165 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #165 (line in Coconut source)
            return IO.__pure__(compressed)  #166 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #167 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut.unmatched  #167 (line in Coconut source)
                exc = _coconut.unmatched  #167 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #167 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #167 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_2[0]  #167 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #167 (line in Coconut source)
            if _coconut_case_match_check_0:  #167 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #167 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #167 (line in Coconut source)
                await putStrLn(str(exc))  #168 (line in Coconut source)
                return tryCompressTools(processes[1:], contents)  #169 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #164 (line in Coconut source)
                    _coconut.match_already_handled()  #164 (line in Coconut source)
                else:  #164 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #164 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #164 (line in Coconut source)
                assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #164 (line in Coconut source)


    if processes:  #160 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_attempt_0)(processes[0])  #160 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(contents)  #160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryCompressTools)  #155 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def pathToName(path: str) -> str:  #172 (line in Coconut source)
    """
    pathToName :: FilePath -> Name
    -- the name of a path: see prelude.Yesod.Static's StaticFiles

    pathToName("js/jquery-3.js") == "js_jquery_3_js"
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(nameOfFile)([path,])  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathToName)  #172 (line in Coconut source)


__all__ = [  #182 (line in Coconut source)
    "closureJs",  #183 (line in Coconut source)
    "compressTool",  #184 (line in Coconut source)
    "concatFiles",  #185 (line in Coconut source)
    "concatFilesWith",  #186 (line in Coconut source)
    "embedDir",  #187 (line in Coconut source)
    "embedDirAt",  #188 (line in Coconut source)
    "embedFile",  #189 (line in Coconut source)
    "embedFileAt",  #190 (line in Coconut source)
    "pathToName",  #191 (line in Coconut source)
    "Process",  #192 (line in Coconut source)
    "tryCompressTools",  #193 (line in Coconut source)
    "uglifyJs",  #194 (line in Coconut source)
    "yuiCSS",  #195 (line in Coconut source)
    "yuiJavascript"]  #196 (line in Coconut source)
