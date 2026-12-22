#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xce8bc5f3

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/System/FilePath.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.FilePath: manipulating file paths as strings (as in Haskell's
filepath package), with the conventions of the current platform.

Haskell's (</>) and (<.>) are combine and addExtension, and the custom
operators </> and <.> (from prelude.System.FilePath import operator </>).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)
import os.path as _path  #10 (line in Coconut source)
import re as _re  #11 (line in Coconut source)

from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)


FilePath = str  #16 (line in Coconut source)

#: the platform's path separator, e.g. "/"
pathSeparator: str = _path.sep  #19 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #19 (line in Coconut source)

#: all the characters that separate path components on this platform
pathSeparators: str = _path.sep + (_path.altsep or "")  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #22 (line in Coconut source)

#: the separator in the PATH environment variable, e.g. ":"
searchPathSeparator: str = _path.pathsep  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)

#: the character that starts a file extension
extSeparator: str = "."  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)


def isPathSeparator(c: str) -> bool:  #31 (line in Coconut source)
    """
    isPathSeparator :: Char -> Bool
    """  #34 (line in Coconut source)
    return c in pathSeparators  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPathSeparator)  #31 (line in Coconut source)


def splitSearchPath(s: str) -> T.List[str]:  #38 (line in Coconut source)
    """
    splitSearchPath :: String -> [FilePath]
    -- splits a PATH-style list (blank entries mean the current directory)
    """  #42 (line in Coconut source)
    return [p or "." for p in s.split(searchPathSeparator)]  #43 (line in Coconut source)


# Extensions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitSearchPath)  #38 (line in Coconut source)


def splitExtension(p: str) -> (_coconut.typing.Tuple[str, str]):  #49 (line in Coconut source)
    """
    splitExtension :: FilePath -> (String, String)
    -- splitExtension("dir/file.tar.gz") == ("dir/file.tar", ".gz"), and
    --  splitExtension(".bashrc") == ("", ".bashrc")
    """  #54 (line in Coconut source)
    _coconut_where_name_0 = takeFileName(p)  #56 (line in Coconut source)
    _coconut_where_dot_0 = _coconut_where_name_0.rfind(extSeparator)  #57 (line in Coconut source)


    return (p, "") if _coconut_where_dot_0 < 0 else (p[:len(p) - len(_coconut_where_name_0) + _coconut_where_dot_0], _coconut_where_name_0[_coconut_where_dot_0:])  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitExtension)  #49 (line in Coconut source)


def takeExtension(p: str) -> str:  #60 (line in Coconut source)
    """
    takeExtension :: FilePath -> String
    """  #63 (line in Coconut source)
    return splitExtension(p)[1]  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeExtension)  #60 (line in Coconut source)


def dropExtension(p: str) -> str:  #67 (line in Coconut source)
    """
    dropExtension :: FilePath -> FilePath
    """  #70 (line in Coconut source)
    return splitExtension(p)[0]  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropExtension)  #67 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def replaceExtension(p: str, ext: str) -> str:  #74 (line in Coconut source)
    """
    replaceExtension :: FilePath -> String -> FilePath
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(addExtension)(dropExtension(p), ext)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceExtension)  #74 (line in Coconut source)


def addExtension(p: str, ext: str) -> str:  #81 (line in Coconut source)
    """
    addExtension :: FilePath -> String -> FilePath
    (<.>) = addExtension
    -- adds ext (with or without its leading dot) to p
    """  #86 (line in Coconut source)
    return p if not ext else p + ext if ext.startswith(extSeparator) else p + extSeparator + ext  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addExtension)  #81 (line in Coconut source)


def hasExtension(p: str) -> bool:  #90 (line in Coconut source)
    """
    hasExtension :: FilePath -> Bool
    """  #93 (line in Coconut source)
    return bool(takeExtension(p))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasExtension)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def isExtensionOf(ext: str, p: str) -> bool:  #97 (line in Coconut source)
    """
    isExtensionOf :: String -> FilePath -> Bool
    -- isExtensionOf("gz", "a.tar.gz") and isExtensionOf(".tar.gz", "a.tar.gz")
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(takeFileName(p).endswith)(ext if ext.startswith(extSeparator) else extSeparator + ext)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isExtensionOf)  #97 (line in Coconut source)


def stripExtension(ext: str, p: str) -> Maybe[str]:  #105 (line in Coconut source)
    """
    stripExtension :: String -> FilePath -> Maybe FilePath
    -- stripExtension("hs.o", "foo.x.hs.o") == Just("foo.x")
    """  #109 (line in Coconut source)
    _coconut_where_dotted_0 = ext if ext.startswith(extSeparator) else extSeparator + ext  #111 (line in Coconut source)


    return Just(p) if not ext else Just(p[:-len(_coconut_where_dotted_0)]) if p.endswith(_coconut_where_dotted_0) else Nothing()  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stripExtension)  #105 (line in Coconut source)


def splitExtensions(p: str) -> (_coconut.typing.Tuple[str, str]):  #114 (line in Coconut source)
    """
    splitExtensions :: FilePath -> (FilePath, String)
    -- splitExtensions("dir/file.tar.gz") == ("dir/file", ".tar.gz")
    """  #118 (line in Coconut source)
    _coconut_where_name_1 = takeFileName(p)  #120 (line in Coconut source)
    _coconut_where_dot_1 = _coconut_where_name_1.find(extSeparator)  #121 (line in Coconut source)
    _coconut_where_exts_0 = _coconut_where_name_1[_coconut_where_dot_1:] if _coconut_where_dot_1 >= 0 else ""  #122 (line in Coconut source)


    return (p[:len(p) - len(_coconut_where_exts_0)], _coconut_where_exts_0)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitExtensions)  #114 (line in Coconut source)


def takeExtensions(p: str) -> str:  #125 (line in Coconut source)
    """
    takeExtensions :: FilePath -> String
    """  #128 (line in Coconut source)
    return splitExtensions(p)[1]  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeExtensions)  #125 (line in Coconut source)


def dropExtensions(p: str) -> str:  #132 (line in Coconut source)
    """
    dropExtensions :: FilePath -> FilePath
    """  #135 (line in Coconut source)
    return splitExtensions(p)[0]  #136 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropExtensions)  #132 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _coconut_op_U3c_U2e_U3e(p: str, ext: str) -> str:  #142 (line in Coconut source)
    """
    (<.>) :: FilePath -> String -> FilePath
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(addExtension)(p, ext)  #146 (line in Coconut source)


# File names and directories:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2e_U3e)  #142 (line in Coconut source)


def splitFileName(p: str) -> (_coconut.typing.Tuple[str, str]):  #152 (line in Coconut source)
    """
    splitFileName :: FilePath -> (String, String)
    -- splitFileName("dir/file.txt") == ("dir/", "file.txt"), and the
    --  directory of a bare file name is "./"
    """  #157 (line in Coconut source)
    _coconut_where_name_2 = (_path.basename)(p.rstrip(pathSeparators)) if p and not isPathSeparator(p[-1]) else ""  #159 (line in Coconut source)
    _coconut_where_directory_0 = p[:len(p) - len(_coconut_where_name_2)]  #160 (line in Coconut source)


    return (_coconut_where_directory_0 or "." + pathSeparator, _coconut_where_name_2)  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitFileName)  #152 (line in Coconut source)


def takeFileName(p: str) -> str:  #163 (line in Coconut source)
    """
    takeFileName :: FilePath -> FilePath
    """  #166 (line in Coconut source)
    return splitFileName(p)[1]  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeFileName)  #163 (line in Coconut source)


def _raw_directory(p: str) -> str:  #170 (line in Coconut source)
    return p[:len(p) - len(takeFileName(p))]  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raw_directory)  #170 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def replaceFileName(p: str, name: str) -> str:  #174 (line in Coconut source)
    """
    replaceFileName :: FilePath -> String -> FilePath
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(combine)(_raw_directory(p), name)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceFileName)  #174 (line in Coconut source)


def dropFileName(p: str) -> str:  #181 (line in Coconut source)
    """
    dropFileName :: FilePath -> FilePath
    """  #184 (line in Coconut source)
    return splitFileName(p)[0]  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropFileName)  #181 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def takeBaseName(p: str) -> str:  #188 (line in Coconut source)
    """
    takeBaseName :: FilePath -> String
    -- the file name without its extension
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(dropExtension)(takeFileName(p))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeBaseName)  #188 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def replaceBaseName(p: str, name: str) -> str:  #196 (line in Coconut source)
    """
    replaceBaseName :: FilePath -> String -> FilePath
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(combine)(_raw_directory(p), addExtension(name, takeExtension(p)))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceBaseName)  #196 (line in Coconut source)


def takeDirectory(p: str) -> str:  #203 (line in Coconut source)
    """
    takeDirectory :: FilePath -> FilePath
    -- takeDirectory("dir/file.txt") == "dir", and "." for a bare file name
    """  #207 (line in Coconut source)
    return _path.dirname(p) or "."  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeDirectory)  #203 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def replaceDirectory(p: str, directory: str) -> str:  #211 (line in Coconut source)
    """
    replaceDirectory :: FilePath -> String -> FilePath
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(combine)(directory, takeFileName(p))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replaceDirectory)  #211 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def combine(a: str, b: str) -> str:  #218 (line in Coconut source)
    """
    combine :: FilePath -> FilePath -> FilePath
    (</>) = combine
    -- joins two paths; if b is absolute, the result is b
    """  #223 (line in Coconut source)
    if a:  #224 (line in Coconut source)
        return _coconut_tail_call_of(_path.join)(a, b)  #224 (line in Coconut source)
    return b  #224 (line in Coconut source)




if not TYPE_CHECKING: _coconut_lazy_annotate_def(combine)  #218 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _coconut_op_U3c_U2f_U3e(a: str, b: str) -> str:  #230 (line in Coconut source)
    """
    (</>) :: FilePath -> FilePath -> FilePath
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(combine)(a, b)  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U3c_U2f_U3e)  #230 (line in Coconut source)


def splitPath(p: str) -> T.List[str]:  #237 (line in Coconut source)
    """
    splitPath :: FilePath -> [FilePath]
    -- splitPath("/dir/file.txt") == ["/", "dir/", "file.txt"]
    """  #241 (line in Coconut source)
    return [part for part in _split_path_parts(p) if part]  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitPath)  #237 (line in Coconut source)


def _split_path_parts(p: str) -> T.List[str]:  #245 (line in Coconut source)
    _coconut_where_root_0 = p[:len(p) - len(p.lstrip(pathSeparators))]  #247 (line in Coconut source)
    _coconut_where_seps_0 = _re.escape(pathSeparators)  #248 (line in Coconut source)


    return [_coconut_where_root_0,] + _re.findall("[^" + _coconut_where_seps_0 + "]+[" + _coconut_where_seps_0 + "]*", p[len(_coconut_where_root_0):])  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_path_parts)  #245 (line in Coconut source)


def splitDirectories(p: str) -> T.List[str]:  #251 (line in Coconut source)
    """
    splitDirectories :: FilePath -> [FilePath]
    -- splitDirectories("/dir/file.txt") == ["/", "dir", "file.txt"]
    """  #255 (line in Coconut source)
    return [part if part == pathSeparator else part.rstrip(pathSeparators) for part in splitPath(p)]  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitDirectories)  #251 (line in Coconut source)


def joinPath(parts: _coconut.typing.Iterable[str]) -> str:  #259 (line in Coconut source)
    """
    joinPath :: [FilePath] -> FilePath
    """  #262 (line in Coconut source)
    return reduce(combine, parts, "")  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(joinPath)  #259 (line in Coconut source)


def normalise(p: str) -> str:  #266 (line in Coconut source)
    """
    normalise :: FilePath -> FilePath
    -- removes redundant separators and "." components (but, unlike
    --  os.path.normpath, keeps ".." components, as Haskell does)
    """  #271 (line in Coconut source)
    _coconut_where_root_1 = pathSeparator if p.startswith(pathSeparator) else ""  #273 (line in Coconut source)
    _coconut_where_body_0 = pathSeparator.join((part for part in p.split(pathSeparator) if part not in ("", ".")))  #274 (line in Coconut source)
    _coconut_where_core_0 = _coconut_where_root_1 + _coconut_where_body_0  #275 (line in Coconut source)
    _coconut_where_ends_with_separator_0 = p.endswith(pathSeparator) or p.endswith(pathSeparator + ".")  #276 (line in Coconut source)


    return _coconut_where_core_0 + pathSeparator if _coconut_where_body_0 and _coconut_where_ends_with_separator_0 else _coconut_where_core_0 or ("." + pathSeparator if _coconut_where_ends_with_separator_0 else ".")  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalise)  #266 (line in Coconut source)


def makeRelative(root: str, p: str) -> str:  #279 (line in Coconut source)
    """
    makeRelative :: FilePath -> FilePath -> FilePath
    -- p relative to root, if p is inside root (otherwise p)
    """  #283 (line in Coconut source)
    _coconut_where_inside_0 = bool(root) and _path.commonpath([_path.abspath(root), _path.abspath(p)]) == _path.abspath(root)  #285 (line in Coconut source)
    _coconut_where_rel_0 = _path.relpath(p, root) if _coconut_where_inside_0 else p  #286 (line in Coconut source)


    return _coconut_where_rel_0 + pathSeparator if _coconut_where_inside_0 and _coconut_where_rel_0 != "." and hasTrailingPathSeparator(p) else _coconut_where_rel_0 if _coconut_where_inside_0 else p  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeRelative)  #279 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def isAbsolute(p: str) -> bool:  #289 (line in Coconut source)
    """
    isAbsolute :: FilePath -> Bool
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(_path.isabs)(p)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isAbsolute)  #289 (line in Coconut source)


def isRelative(p: str) -> bool:  #296 (line in Coconut source)
    """
    isRelative :: FilePath -> Bool
    """  #299 (line in Coconut source)
    return not isAbsolute(p)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isRelative)  #296 (line in Coconut source)


def hasTrailingPathSeparator(p: str) -> bool:  #303 (line in Coconut source)
    """
    hasTrailingPathSeparator :: FilePath -> Bool
    """  #306 (line in Coconut source)
    return bool(p) and isPathSeparator(p[-1])  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hasTrailingPathSeparator)  #303 (line in Coconut source)


def addTrailingPathSeparator(p: str) -> str:  #310 (line in Coconut source)
    """
    addTrailingPathSeparator :: FilePath -> FilePath
    """  #313 (line in Coconut source)
    return p if hasTrailingPathSeparator(p) else p + pathSeparator  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addTrailingPathSeparator)  #310 (line in Coconut source)


def dropTrailingPathSeparator(p: str) -> str:  #317 (line in Coconut source)
    """
    dropTrailingPathSeparator :: FilePath -> FilePath
    """  #320 (line in Coconut source)
    return p.rstrip(pathSeparators) or p[:1] if hasTrailingPathSeparator(p) else p  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropTrailingPathSeparator)  #317 (line in Coconut source)


def equalFilePath(a: str, b: str) -> bool:  #324 (line in Coconut source)
    """
    equalFilePath :: FilePath -> FilePath -> Bool
    """  #327 (line in Coconut source)
    return dropTrailingPathSeparator(normalise(a)) == dropTrailingPathSeparator(normalise(b))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(equalFilePath)  #324 (line in Coconut source)


def isValid(p: str) -> bool:  #331 (line in Coconut source)
    """
    isValid :: FilePath -> Bool
    """  #334 (line in Coconut source)
    return bool(p) and "\0" not in p  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isValid)  #331 (line in Coconut source)


__all__ = ["FilePath", "pathSeparator", "pathSeparators", "searchPathSeparator", "extSeparator", "isPathSeparator", "splitSearchPath", "splitExtension", "takeExtension", "dropExtension", "replaceExtension", "addExtension", "hasExtension", "isExtensionOf", "stripExtension", "splitExtensions", "takeExtensions", "dropExtensions", "_coconut_op_U3c_U2e_U3e", "splitFileName", "takeFileName", "replaceFileName", "dropFileName", "takeBaseName", "replaceBaseName", "takeDirectory", "replaceDirectory", "combine", "_coconut_op_U3c_U2f_U3e", "splitPath", "splitDirectories", "joinPath", "normalise", "makeRelative", "isAbsolute", "isRelative", "hasTrailingPathSeparator", "addTrailingPathSeparator", "dropTrailingPathSeparator", "equalFilePath", "isValid"]  #338 (line in Coconut source)
