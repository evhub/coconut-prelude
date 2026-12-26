#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc4d89ec9

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Data/Text/IO/Utf8.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Text.IO.Utf8: Text input and output that's always in UTF-8, whatever
the locale or the handle's encoding, and doesn't translate line endings.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Data.Text.Encoding import encodeUtf8  #10 (line in Coconut source)
from prelude.Data.Text.Encoding import decodeUtf8  #10 (line in Coconut source)
import prelude.Data.ByteString as _B  #11 (line in Coconut source)


@_coconut_tco  #14 (line in Coconut source)
def readFile(path: str) -> IO[str]:  #14 (line in Coconut source)
    """
    readFile :: FilePath -> IO Text
    """  #17 (line in Coconut source)
    return _coconut_tail_call_of(_B.readFile(path).__fmap__)(decodeUtf8)  #18 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #14 (line in Coconut source)


@_coconut_tco  #21 (line in Coconut source)
def writeFile(path: str, t: str) -> IO[Unit]:  #21 (line in Coconut source)
    """
    writeFile :: FilePath -> Text -> IO ()
    """  #24 (line in Coconut source)
    return _coconut_tail_call_of(_B.writeFile)(path, encodeUtf8(t))  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #21 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def appendFile(path: str, t: str) -> IO[Unit]:  #28 (line in Coconut source)
    """
    appendFile :: FilePath -> Text -> IO ()
    """  #31 (line in Coconut source)
    return _coconut_tail_call_of(_B.appendFile)(path, encodeUtf8(t))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendFile)  #28 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def hGetContents(h: T.Any) -> IO[str]:  #35 (line in Coconut source)
    """
    hGetContents :: Handle -> IO Text
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(_B.hGetContents(h).__fmap__)(decodeUtf8)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetContents)  #35 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def hGetLine(h: T.Any) -> IO[str]:  #42 (line in Coconut source)
    """
    hGetLine :: Handle -> IO Text
    """  #45 (line in Coconut source)
    return _coconut_tail_call_of(_B.hGetLine(h).__fmap__)(decodeUtf8)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hGetLine)  #42 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def hPutStr(h: T.Any, t: str) -> IO[Unit]:  #49 (line in Coconut source)
    """
    hPutStr :: Handle -> Text -> IO ()
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(_B.hPut)(h, encodeUtf8(t))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutStr)  #49 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def hPutStrLn(h: T.Any, t: str) -> IO[Unit]:  #56 (line in Coconut source)
    """
    hPutStrLn :: Handle -> Text -> IO ()
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(hPutStr)(h, t + "\n")  #60 (line in Coconut source)


#: getContents :: IO Text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hPutStrLn)  #56 (line in Coconut source)


getContents: IO[str] = _B.getContents.__fmap__(decodeUtf8)  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)

#: getLine :: IO Text
getLine: IO[str] = _B.getLine.__fmap__(decodeUtf8)  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def putStr(t: str) -> IO[Unit]:  #70 (line in Coconut source)
    """
    putStr :: Text -> IO ()
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(_B.putStr)(encodeUtf8(t))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStr)  #70 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def putStrLn(t: str) -> IO[Unit]:  #77 (line in Coconut source)
    """
    putStrLn :: Text -> IO ()
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(putStr)(t + "\n")  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putStrLn)  #77 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def interact(func: _coconut.typing.Callable[[str], str]) -> IO[Unit]:  #84 (line in Coconut source)
    """
    interact :: (Text -> Text) -> IO ()
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(getContents.__bind__)(_coconut_base_compose(func, (putStr, 0, False)))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interact)  #84 (line in Coconut source)


__all__ = [  #91 (line in Coconut source)
    "readFile",  #92 (line in Coconut source)
    "writeFile",  #93 (line in Coconut source)
    "appendFile",  #94 (line in Coconut source)
    "hGetContents",  #95 (line in Coconut source)
    "hGetLine",  #96 (line in Coconut source)
    "hPutStr",  #97 (line in Coconut source)
    "hPutStrLn",  #98 (line in Coconut source)
    "interact",  #99 (line in Coconut source)
    "getContents",  #100 (line in Coconut source)
    "getLine",  #101 (line in Coconut source)
    "putStr",  #102 (line in Coconut source)
    "putStrLn"]  #103 (line in Coconut source)
