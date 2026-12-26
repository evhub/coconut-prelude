#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1bf6627f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Hakyll/Core/Configuration.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Core.Configuration (the hakyll package): where the files of a site are,
and other settings.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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



import os as _os  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.Hakyll.Core.Util.String import removeWinPathSeparator  #9 (line in Coconut source)
from prelude.Network.Wai.Application.Static import defaultFileServerSettings  #10 (line in Coconut source)
from prelude.Network.Wai.Application.Static import StaticSettings  #10 (line in Coconut source)
from prelude.System.Exit import ExitCode  #14 (line in Coconut source)
from prelude.System.FilePath import takeExtension  #15 (line in Coconut source)
from prelude.System.FilePath import takeFileName  #15 (line in Coconut source)
from prelude.System.Process import system  #16 (line in Coconut source)


def _is_ignored(path: str) -> bool:  #19 (line in Coconut source)
    _coconut_where_name_0 = takeFileName(path)  #23 (line in Coconut source)


    return (_coconut_where_name_0.startswith((".", "#")) or _coconut_where_name_0.endswith(("~", ".swp"))  #20 (line in Coconut source)
        or _coconut_where_name_0 in ("__pycache__", "__coconut_cache__"))  #21 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_ignored)  #19 (line in Coconut source)


class Configuration(_coconut.NamedTuple("Configuration", [("destinationDirectory", 'str'), ("storeDirectory", 'str'), ("tmpDirectory", 'str'), ("providerDirectory", 'str'), ("ignoreFile", '_coconut.typing.Callable[[str], bool]'), ("checkHtmlFile", '_coconut.typing.Callable[[str], bool]'), ("watchIgnore", '_coconut.typing.Callable[[str], bool]'), ("deployCommand", 'str'), ("deploySite", '_coconut.typing.Callable[[Configuration], IO[ExitCode]]'), ("inMemoryCache", 'bool'), ("previewHost", 'str'), ("previewPort", 'int'), ("previewSettings", '_coconut.typing.Callable[[str], StaticSettings]')])):  #26 (line in Coconut source)
    """
    data Configuration = Configuration {
        destinationDirectory :: FilePath,  -- where the site goes
        storeDirectory :: FilePath,  -- where the cache is
        tmpDirectory :: FilePath,
        providerDirectory :: FilePath,  -- where the files that it's made from are
        ignoreFile :: FilePath -> Bool,  -- which of those aren't part of it
        checkHtmlFile :: FilePath -> Bool,  -- which files to check the links of
        watchIgnore :: FilePath -> Bool,  -- which files' changes don't matter to watch
        deployCommand :: String,  -- a command that uploads the site
        deploySite :: Configuration -> IO ExitCode,  -- what does it, which runs the command
        inMemoryCache :: Bool,
        previewHost :: String,
        previewPort :: Int,
        previewSettings :: FilePath -> StaticSettings
    }
    -- with defaults for all of them: Configuration(destinationDirectory="public")
    """  #58 (line in Coconut source)

    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('destinationDirectory', 'storeDirectory', 'tmpDirectory', 'providerDirectory', 'ignoreFile', 'checkHtmlFile', 'watchIgnore', 'deployCommand', 'deploySite', 'inMemoryCache', 'previewHost', 'previewPort', 'previewSettings')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        destinationDirectory: str  #26 (line in Coconut source)
        storeDirectory: str  #26 (line in Coconut source)
        tmpDirectory: str  #26 (line in Coconut source)
        providerDirectory: str  #26 (line in Coconut source)
        ignoreFile: _coconut.typing.Callable[[str], bool]  #26 (line in Coconut source)
        checkHtmlFile: _coconut.typing.Callable[[str], bool]  #26 (line in Coconut source)
        watchIgnore: _coconut.typing.Callable[[str], bool]  #26 (line in Coconut source)
        deployCommand: str  #26 (line in Coconut source)
        deploySite: _coconut.typing.Callable[[Configuration], IO[ExitCode]]  #26 (line in Coconut source)
        inMemoryCache: bool  #26 (line in Coconut source)
        previewHost: str  #26 (line in Coconut source)
        previewPort: int  #26 (line in Coconut source)
        previewSettings: _coconut.typing.Callable[[str], StaticSettings]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (destinationDirectory, storeDirectory, tmpDirectory, providerDirectory, ignoreFile, checkHtmlFile, watchIgnore, deployCommand, deploySite, inMemoryCache, previewHost, previewPort, previewSettings,) = _coconut.data_field_getters(13)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    def __new__(cls,  #26 (line in Coconut source)
        destinationDirectory: str="_site",  #27 (line in Coconut source)
        storeDirectory: str="_cache",  #28 (line in Coconut source)
        tmpDirectory: str="_cache/tmp",  #29 (line in Coconut source)
        providerDirectory: str=".",  #30 (line in Coconut source)
        ignoreFile: _coconut.typing.Callable[[str], bool]=_is_ignored,  #31 (line in Coconut source)
        checkHtmlFile: _coconut.typing.Callable[[str], bool]=lambda path: takeExtension(path) in (".html", ".xhtml"),  #32 (line in Coconut source)
        watchIgnore: _coconut.typing.Callable[[str], bool]=lambda _: False,  #33 (line in Coconut source)
        deployCommand: str="echo 'No deploy command specified' && exit 1",  #34 (line in Coconut source)
        deploySite: _coconut.typing.Callable[[Configuration], IO[ExitCode]]=lambda config: system(config.deployCommand),  #35 (line in Coconut source)
        inMemoryCache: bool=True,  #36 (line in Coconut source)
        previewHost: str="127.0.0.1",  #37 (line in Coconut source)
        previewPort: int=8000,  #38 (line in Coconut source)
        previewSettings: _coconut.typing.Callable[[str], StaticSettings]=defaultFileServerSettings):  #39 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (destinationDirectory, storeDirectory, tmpDirectory, providerDirectory, ignoreFile, checkHtmlFile, watchIgnore, deployCommand, deploySite, inMemoryCache, previewHost, previewPort, previewSettings))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12]}  #26 (line in Coconut source)
        _field_defaults = {"destinationDirectory": __new__.__defaults__[0], "storeDirectory": __new__.__defaults__[1], "tmpDirectory": __new__.__defaults__[2], "providerDirectory": __new__.__defaults__[3], "ignoreFile": __new__.__defaults__[4], "checkHtmlFile": __new__.__defaults__[5], "watchIgnore": __new__.__defaults__[6], "deployCommand": __new__.__defaults__[7], "deploySite": __new__.__defaults__[8], "inMemoryCache": __new__.__defaults__[9], "previewHost": __new__.__defaults__[10], "previewPort": __new__.__defaults__[11], "previewSettings": __new__.__defaults__[12]}  #26 (line in Coconut source)

    @staticmethod  #60 (line in Coconut source)
    def __def__() -> Configuration:  #61 (line in Coconut source)
        return defaultConfiguration  #61 (line in Coconut source)


    #: defaultConfiguration :: Configuration

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('destinationDirectory', 'storeDirectory', 'tmpDirectory', 'providerDirectory', 'ignoreFile', 'checkHtmlFile', 'watchIgnore', 'deployCommand', 'deploySite', 'inMemoryCache', 'previewHost', 'previewPort', 'previewSettings'))  #61 (line in Coconut source)

defaultConfiguration: Configuration = Configuration()  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def _is_in(directory: str, path: str) -> bool:  #68 (line in Coconut source)
    if TYPE_CHECKING:  #69 (line in Coconut source)
        return path == directory or path.startswith(directory.rstrip(_os.sep) + _os.sep)  #69 (line in Coconut source)
    else:  #69 (line in Coconut source)
        _coconut_tail_operand_0 = path == directory  #69 (line in Coconut source)
        if _coconut_tail_operand_0:  #69 (line in Coconut source)
            return _coconut_tail_operand_0  #69 (line in Coconut source)
        return _coconut_tail_call_of(path.startswith)(directory.rstrip(_os.sep) + _os.sep)  #69 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_in)  #68 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def shouldIgnoreFile(config: Configuration, path: str) -> IO[bool]:  #72 (line in Coconut source)
    """
    shouldIgnoreFile :: Configuration -> FilePath -> IO Bool
    -- whether a file, or everything in a directory, isn't part of what the
    --  site is made from, given its path in the providerDirectory or an
    --  absolute one
    """  #78 (line in Coconut source)
    _coconut_where_full_0 = _os.path.realpath(_os.path.join(config.providerDirectory, path))  #86 (line in Coconut source)


    return _coconut_tail_call_of(IO)(lambda: (  #79 (line in Coconut source)
        config.ignoreFile(removeWinPathSeparator(path)) or any(  #80 (line in Coconut source)
            (_is_in(_os.path.realpath(directory), _coconut_where_full_0) for directory in (  #81 (line in Coconut source)
                config.destinationDirectory, config.storeDirectory, config.tmpDirectory)))))  #82 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldIgnoreFile)  #72 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def shouldWatchIgnore(config: Configuration, path: str) -> IO[bool]:  #89 (line in Coconut source)
    """
    shouldWatchIgnore :: Configuration -> FilePath -> IO Bool
    -- whether watch does nothing if a file changes
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(shouldIgnoreFile(config, path).__fmap__)(  #94 (line in Coconut source)
        lambda ignored: ignored or config.watchIgnore(  #95 (line in Coconut source)
            _os.path.relpath(path, _os.path.realpath(config.providerDirectory))))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldWatchIgnore)  #89 (line in Coconut source)


__all__ = [  #101 (line in Coconut source)
    "Configuration",  #102 (line in Coconut source)
    "defaultConfiguration",  #103 (line in Coconut source)
    "shouldIgnoreFile",  #104 (line in Coconut source)
    "shouldWatchIgnore"]  #105 (line in Coconut source)
