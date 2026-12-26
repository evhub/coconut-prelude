#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf445908c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Hakyll/Main.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Main (the hakyll package): a site's program.

    if __name__ == "__main__":
        unIO(hakyll(
            match_("images/*", route(idRoute), compile_(copyFileCompiler)),
            match_("templates/*", compile_(templateBodyCompiler)),
            ...
        ))

    python site.py build    makes the site, in _site
    python site.py watch    does so whenever something changes, and shows it
"""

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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.classes import liftA2  #17 (line in Coconut source)
from prelude.base.classes import mappend  #17 (line in Coconut source)
from prelude.base.classes import seqM  #17 (line in Coconut source)
from prelude.base.do_notation import do  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.Hakyll.Check import All  #21 (line in Coconut source)
from prelude.Hakyll.Check import InternalLinks  #21 (line in Coconut source)
from prelude.Hakyll.Core.Configuration import Configuration  #22 (line in Coconut source)
from prelude.Hakyll.Core.Configuration import defaultConfiguration  #22 (line in Coconut source)
from prelude.Hakyll.Core.Rules import allOf  #23 (line in Coconut source)
from prelude.Hakyll.Core.Rules import Rules  #23 (line in Coconut source)
from prelude.Hakyll.Core.Runtime import RunMode  #24 (line in Coconut source)
from prelude.Hakyll.Core.Runtime import RunModeNormal  #24 (line in Coconut source)
from prelude.Hakyll.Core.Runtime import RunModePrintOutOfDate  #24 (line in Coconut source)
from prelude.Options.Applicative import auto  #25 (line in Coconut source)
from prelude.Options.Applicative import command  #25 (line in Coconut source)
from prelude.Options.Applicative import customExecParser  #25 (line in Coconut source)
from prelude.Options.Applicative import execParserPure  #25 (line in Coconut source)
from prelude.Options.Applicative import flag  #25 (line in Coconut source)
from prelude.Options.Applicative import fullDesc  #25 (line in Coconut source)
from prelude.Options.Applicative import help  #25 (line in Coconut source)
from prelude.Options.Applicative import helper  #25 (line in Coconut source)
from prelude.Options.Applicative import info  #25 (line in Coconut source)
from prelude.Options.Applicative import long  #25 (line in Coconut source)
from prelude.Options.Applicative import option  #25 (line in Coconut source)
from prelude.Options.Applicative import Parser  #25 (line in Coconut source)
from prelude.Options.Applicative import ParserInfo  #25 (line in Coconut source)
from prelude.Options.Applicative import ParserPrefs  #25 (line in Coconut source)
from prelude.Options.Applicative import ParserResult  #25 (line in Coconut source)
from prelude.Options.Applicative import prefs  #25 (line in Coconut source)
from prelude.Options.Applicative import progDesc  #25 (line in Coconut source)
from prelude.Options.Applicative import short  #25 (line in Coconut source)
from prelude.Options.Applicative import showHelpOnError  #25 (line in Coconut source)
from prelude.Options.Applicative import strOption  #25 (line in Coconut source)
from prelude.Options.Applicative import subparser  #25 (line in Coconut source)
from prelude.Options.Applicative import switch  #25 (line in Coconut source)
from prelude.Options.Applicative import value  #25 (line in Coconut source)
from prelude.System.Environment import getProgName  #50 (line in Coconut source)
from prelude.System.Exit import ExitCode  #51 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #51 (line in Coconut source)
from prelude.System.Exit import exitWith  #51 (line in Coconut source)
import prelude.Hakyll.Commands as Commands  #52 (line in Coconut source)
import prelude.Hakyll.Core.Logger as Logger  #53 (line in Coconut source)


class _coconut_union_Command(_coconut.union_base):  #56 (line in Coconut source)
    """
    data Command
        = Build RunMode
        | Check {internal_links :: Bool}
        | Clean
        | Deploy
        | Preview {port :: Int}
        | Rebuild
        | Server {host :: String, port :: Int}
        | Watch {host :: String, port :: Int, no_server :: Bool}
    """  #67 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Build], _coconut.typing.Type[Check], _coconut.typing.Type[Clean], _coconut.typing.Type[Deploy], _coconut.typing.Type[Preview], _coconut.typing.Type[Rebuild], _coconut.typing.Type[Server], _coconut.typing.Type[Watch]], ...]]'  #56 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Command]]'  #56 (line in Coconut source)
    else:  #56 (line in Coconut source)
        _coconut_union_variants = ('Build', 'Check', 'Clean', 'Deploy', 'Preview', 'Rebuild', 'Server', 'Watch')  #56 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Command = _coconut.class_named(_coconut_py_str('Command'))(_coconut_union_Command)  #56 (line in Coconut source)
class Build(_coconut_union_Command, _coconut.NamedTuple("Build", [("mode", 'RunMode')]), _coconut.union_variant):  #68 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('mode',)  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        mode: RunMode  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mode,) = _coconut.data_field_getters(1)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mode',))  #68 (line in Coconut source)
class Check(_coconut_union_Command, _coconut.NamedTuple("Check", [("internal_links", 'bool')]), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('internal_links',)  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        internal_links: bool  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (internal_links,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('internal_links',))  #69 (line in Coconut source)
class Clean(_coconut_union_Command, _coconut.collections.namedtuple("Clean", ()), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ()  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)

class Deploy(_coconut_union_Command, _coconut.collections.namedtuple("Deploy", ()), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ()  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)

class Preview(_coconut_union_Command, _coconut.NamedTuple("Preview", [("port", 'int')]), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ('port',)  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        port: int  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (port,) = _coconut.data_field_getters(1)  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('port',))  #72 (line in Coconut source)
class Rebuild(_coconut_union_Command, _coconut.collections.namedtuple("Rebuild", ()), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ()  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)

class Server(_coconut_union_Command, _coconut.NamedTuple("Server", [("host", 'str'), ("port", 'int')]), _coconut.union_variant):  #74 (line in Coconut source)
    __slots__ = ()  #74 (line in Coconut source)
    _coconut_is_data = True  #74 (line in Coconut source)
    __match_args__ = ('host', 'port')  #74 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #74 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #74 (line in Coconut source)
    def __eq__(self, other):  #74 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #74 (line in Coconut source)
    def __hash__(self):  #74 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #74 (line in Coconut source)
    if not TYPE_CHECKING:  #74 (line in Coconut source)
        host: str  #74 (line in Coconut source)
        port: int  #74 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #74 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #74 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #74 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #74 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #74 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (host, port,) = _coconut.data_field_getters(2)  #74 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #74 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('host', 'port'))  #74 (line in Coconut source)
class Watch(_coconut_union_Command, _coconut.NamedTuple("Watch", [("host", 'str'), ("port", 'int'), ("no_server", 'bool')]), _coconut.union_variant):  #75 (line in Coconut source)
    __slots__ = ()  #75 (line in Coconut source)
    _coconut_is_data = True  #75 (line in Coconut source)
    __match_args__ = ('host', 'port', 'no_server')  #75 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #75 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #75 (line in Coconut source)
    def __eq__(self, other):  #75 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #75 (line in Coconut source)
    def __hash__(self):  #75 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #75 (line in Coconut source)
    if not TYPE_CHECKING:  #75 (line in Coconut source)
        host: str  #75 (line in Coconut source)
        port: int  #75 (line in Coconut source)
        no_server: bool  #75 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #75 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #75 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #75 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #75 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #75 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (host, port, no_server,) = _coconut.data_field_getters(3)  #75 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #75 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('host', 'port', 'no_server'))  #75 (line in Coconut source)


if TYPE_CHECKING:  #56 (line in Coconut source)
    Command = Build | Check | Clean | Deploy | Preview | Rebuild | Server | Watch  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    _coconut_union_Command.__union_variants__ = (Build, Check, Clean, Deploy, Preview, Rebuild, Server, Watch)  #56 (line in Coconut source)
    _coconut_union_Command.__union__ = _coconut_union_Command  #56 (line in Coconut source)
    Command = _coconut_union_Command  #56 (line in Coconut source)

class Options(_coconut.NamedTuple("Options", [("verbosity", 'bool'), ("optCommand", 'Command')])):  #78 (line in Coconut source)
    """
    data Options = Options {verbosity :: Bool, optCommand :: Command}
    """  #81 (line in Coconut source)


    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('verbosity', 'optCommand')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        verbosity: bool  #78 (line in Coconut source)
        optCommand: Command  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (verbosity, optCommand,) = _coconut.data_field_getters(2)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('verbosity', 'optCommand'))  #78 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def hakyll(*rules: T.Any) -> IO[Unit]:  #84 (line in Coconut source)
    """
    hakyll :: Rules a -> IO ()
    -- does what the command line says, and exits
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(hakyllWith)(defaultConfiguration, *rules)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hakyll)  #84 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def hakyllWith(config: Configuration, *rules: T.Any) -> IO[Unit]:  #92 (line in Coconut source)
    """
    hakyllWith :: Configuration -> Rules a -> IO ()
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(hakyllWithExitCode(config, *rules).__bind__)(exitWith)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hakyllWith)  #92 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def hakyllWithArgs(config: Configuration, options: Options, *rules: T.Any) -> IO[Unit]:  #99 (line in Coconut source)
    """
    hakyllWithArgs :: Configuration -> Options -> Rules a -> IO ()
    -- does what the options say
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(hakyllWithExitCodeAndArgs(config, options, *rules).__bind__)(exitWith)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hakyllWithArgs)  #99 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def hakyllWithExitCode(config: Configuration, *rules: T.Any) -> IO[ExitCode]:  #107 (line in Coconut source)
    """
    hakyllWithExitCode :: Configuration -> Rules a -> IO ExitCode
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(defaultParser(config).__bind__)(  #111 (line in Coconut source)
        lambda options: hakyllWithExitCodeAndArgs(config, options, *rules))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hakyllWithExitCode)  #107 (line in Coconut source)


@do  #116 (line in Coconut source)
async def hakyllWithExitCodeAndArgs(  #117 (line in Coconut source)
    config: Configuration,  #118 (line in Coconut source)
    options: Options,  #119 (line in Coconut source)
    *rules: T.Any  #120 (line in Coconut source)
    ) -> IO[ExitCode]:  #121 (line in Coconut source)
    """
    hakyllWithExitCodeAndArgs :: Configuration -> Options -> Rules a -> IO ExitCode
    """  #124 (line in Coconut source)
    logger = await Logger.new(Logger.Debug() if options.verbosity else Logger.Message())  #125 (line in Coconut source)
    return _invoke(options.optCommand, config, logger, allOf(*rules))  #126 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(hakyllWithExitCodeAndArgs)  #116 (line in Coconut source)


if TYPE_CHECKING:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    def _invoke(wanted: Command, config: Configuration, logger: Logger.Logger, rules: Rules[Unit]) -> IO[ExitCode]:  #129 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #129 (line in Coconut source)
            if _coconut.isinstance(wanted, Build) or _coconut.isinstance(wanted, Check) or _coconut.isinstance(wanted, Clean) or _coconut.isinstance(wanted, Deploy) or _coconut.isinstance(wanted, Preview) or _coconut.isinstance(wanted, Rebuild) or _coconut.isinstance(wanted, Server) or _coconut.isinstance(wanted, Watch):  #129 (line in Coconut source)
                pass  #129 (line in Coconut source)
            else:  #129 (line in Coconut source)
                _coconut.match_must_be_total(wanted)  #129 (line in Coconut source)
        if _coconut.isinstance(wanted, Build):  #136 (line in Coconut source)
            mode = wanted.mode  #136 (line in Coconut source)
            return Commands.build(  #136 (line in Coconut source)
                mode, config, logger, rules)  #137 (line in Coconut source)
        if _coconut.isinstance(wanted, Check):  #139 (line in Coconut source)
            internal = wanted.internal_links  #139 (line in Coconut source)
            return Commands.check(  #139 (line in Coconut source)
                config, logger, InternalLinks() if internal else All())  #140 (line in Coconut source)
        if _coconut.isinstance(wanted, Clean):  #142 (line in Coconut source)
            return _well(Commands.clean(config, logger))  #142 (line in Coconut source)
        if _coconut.isinstance(wanted, Deploy):  #143 (line in Coconut source)
            return Commands.deploy(config)  #143 (line in Coconut source)
        if _coconut.isinstance(wanted, Preview):  #144 (line in Coconut source)
            _coconut_case_port_0 = wanted.port  #144 (line in Coconut source)
            return _well(  #144 (line in Coconut source)
                Commands.preview(config, logger, rules, _coconut_case_port_0))  #145 (line in Coconut source)
        if _coconut.isinstance(wanted, Rebuild):  #147 (line in Coconut source)
            return Commands.rebuild(config, logger, rules)  #147 (line in Coconut source)
        if _coconut.isinstance(wanted, Server):  #148 (line in Coconut source)
            _coconut_case_host_0 = wanted.host  #148 (line in Coconut source)
            _coconut_case_port_1 = wanted.port  #148 (line in Coconut source)
            return _well(  #148 (line in Coconut source)
                Commands.server(config, logger, _coconut_case_host_0, _coconut_case_port_1))  #149 (line in Coconut source)
        if _coconut.isinstance(wanted, Watch):  #151 (line in Coconut source)
            _coconut_case_host_1 = wanted.host  #151 (line in Coconut source)
            _coconut_case_port_2 = wanted.port  #151 (line in Coconut source)
            no_server = wanted.no_server  #151 (line in Coconut source)
            return _well(  #151 (line in Coconut source)
                Commands.watch(config, logger, _coconut_case_host_1, _coconut_case_port_2, not no_server, rules))  #152 (line in Coconut source)


        raise _coconut.NotImplementedError  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    @_coconut_tco  #129 (line in Coconut source)
    @_coconut_match_params('1 wanted, config, logger, rules', {"wanted": 'Command', "config": 'Configuration', "logger": 'Logger.Logger', "rules": 'Rules[Unit]', "return": 'IO[ExitCode]'})  #129 (line in Coconut source)
    def _invoke(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #129 (line in Coconut source)
        if not _coconut_match_check_0:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("config" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("logger" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("rules" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #136 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("config")  #136 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("logger")  #136 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rules")  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Build):  #136 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Build and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Build, 'Build', 1)  #136 (line in Coconut source)
                    _coconut_match_set_name_config = _coconut_match_temp_1  #136 (line in Coconut source)
                    _coconut_match_set_name_logger = _coconut_match_temp_2  #136 (line in Coconut source)
                    _coconut_match_set_name_rules = _coconut_match_temp_3  #136 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #136 (line in Coconut source)
                        _coconut_match_set_name_mode = _coconut_match_temp_4[0]  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #136 (line in Coconut source)
                config = _coconut_match_set_name_config  #136 (line in Coconut source)
                logger = _coconut_match_set_name_logger  #136 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #136 (line in Coconut source)

                return _coconut_tail_call_of(Commands.build)(  #136 (line in Coconut source)
                    mode, config, logger, rules)  #137 (line in Coconut source)

        if not _coconut_match_check_0:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("config" not in _coconut_match_kwargs) and ("logger" not in _coconut_match_kwargs):  #139 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #139 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_args[1]  #139 (line in Coconut source)
                _coconut_match_set_name_logger = _coconut_match_args[2]  #139 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Check):  #139 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is Check and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, Check, 'Check', 1)  #139 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_internal = _coconut_match_temp_6[0]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_match_check_0:  #139 (line in Coconut source)
                internal = _coconut_match_set_name_internal  #139 (line in Coconut source)
                config = _coconut_match_set_name_config  #139 (line in Coconut source)
                logger = _coconut_match_set_name_logger  #139 (line in Coconut source)

                return _coconut_tail_call_of(Commands.check)(  #139 (line in Coconut source)
                    config, logger, InternalLinks() if internal else All())  #140 (line in Coconut source)

        if not _coconut_match_check_0:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("config" not in _coconut_match_kwargs) and ("logger" not in _coconut_match_kwargs):  #142 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #142 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_args[1]  #142 (line in Coconut source)
                _coconut_match_set_name_logger = _coconut_match_args[2]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Clean):  #142 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is Clean and _coconut.len(_coconut_match_temp_7) == 0 else _coconut_match_data_fields(_coconut_match_temp_7, Clean, 'Clean', 0)  #142 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_0 = True  #142 (line in Coconut source)
            if _coconut_match_check_0:  #142 (line in Coconut source)
                config = _coconut_match_set_name_config  #142 (line in Coconut source)
                logger = _coconut_match_set_name_logger  #142 (line in Coconut source)

                return _coconut_tail_call_of(_well)(Commands.clean(config, logger))  #142 (line in Coconut source)

        if not _coconut_match_check_0:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #143 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("config" not in _coconut_match_kwargs):  #143 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #143 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_args[1]  #143 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Deploy):  #143 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Deploy and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, Deploy, 'Deploy', 0)  #143 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_0 = True  #143 (line in Coconut source)
            if _coconut_match_check_0:  #143 (line in Coconut source)
                config = _coconut_match_set_name_config  #143 (line in Coconut source)

                return _coconut_tail_call_of(Commands.deploy)(config)  #143 (line in Coconut source)

        if not _coconut_match_check_0:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("config" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("logger" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("rules" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #144 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("config")  #144 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("logger")  #144 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rules")  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Preview):  #144 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Preview and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, Preview, 'Preview', 1)  #144 (line in Coconut source)
                    _coconut_match_set_name_config = _coconut_match_temp_12  #144 (line in Coconut source)
                    _coconut_match_set_name_logger = _coconut_match_temp_13  #144 (line in Coconut source)
                    _coconut_match_set_name_rules = _coconut_match_temp_14  #144 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #144 (line in Coconut source)
                        _coconut_match_set_name_port = _coconut_match_temp_15[0]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_match_check_0:  #144 (line in Coconut source)
                port = _coconut_match_set_name_port  #144 (line in Coconut source)
                config = _coconut_match_set_name_config  #144 (line in Coconut source)
                logger = _coconut_match_set_name_logger  #144 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #144 (line in Coconut source)

                return _coconut_tail_call_of(_well)(  #144 (line in Coconut source)
                    Commands.preview(config, logger, rules, port))  #145 (line in Coconut source)

        if not _coconut_match_check_0:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("config" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("logger" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("rules" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #147 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("config")  #147 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("logger")  #147 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rules")  #147 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Rebuild):  #147 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is Rebuild and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, Rebuild, 'Rebuild', 0)  #147 (line in Coconut source)
                    _coconut_match_set_name_config = _coconut_match_temp_17  #147 (line in Coconut source)
                    _coconut_match_set_name_logger = _coconut_match_temp_18  #147 (line in Coconut source)
                    _coconut_match_set_name_rules = _coconut_match_temp_19  #147 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_0 = True  #147 (line in Coconut source)
            if _coconut_match_check_0:  #147 (line in Coconut source)
                config = _coconut_match_set_name_config  #147 (line in Coconut source)
                logger = _coconut_match_set_name_logger  #147 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #147 (line in Coconut source)

                return _coconut_tail_call_of(Commands.rebuild)(config, logger, rules)  #147 (line in Coconut source)

        if not _coconut_match_check_0:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("config" not in _coconut_match_kwargs) and ("logger" not in _coconut_match_kwargs):  #148 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #148 (line in Coconut source)
                _coconut_match_set_name_config = _coconut_match_args[1]  #148 (line in Coconut source)
                _coconut_match_set_name_logger = _coconut_match_args[2]  #148 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Server):  #148 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Server and _coconut.len(_coconut_match_temp_21) == 2 else _coconut_match_data_fields(_coconut_match_temp_21, Server, 'Server', 2)  #148 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #148 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_temp_22[0]  #148 (line in Coconut source)
                        _coconut_match_set_name_port = _coconut_match_temp_22[1]  #148 (line in Coconut source)
                        if not _coconut_match_kwargs:  #148 (line in Coconut source)
                            _coconut_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_match_check_0:  #148 (line in Coconut source)
                host = _coconut_match_set_name_host  #148 (line in Coconut source)
                port = _coconut_match_set_name_port  #148 (line in Coconut source)
                config = _coconut_match_set_name_config  #148 (line in Coconut source)
                logger = _coconut_match_set_name_logger  #148 (line in Coconut source)

                return _coconut_tail_call_of(_well)(  #148 (line in Coconut source)
                    Commands.server(config, logger, host, port))  #149 (line in Coconut source)

        if not _coconut_match_check_0:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("config" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("logger" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("rules" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #151 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("config")  #151 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("logger")  #151 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("rules")  #151 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Watch):  #151 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Watch and _coconut.len(_coconut_match_temp_23) == 3 else _coconut_match_data_fields(_coconut_match_temp_23, Watch, 'Watch', 3)  #151 (line in Coconut source)
                    _coconut_match_set_name_config = _coconut_match_temp_24  #151 (line in Coconut source)
                    _coconut_match_set_name_logger = _coconut_match_temp_25  #151 (line in Coconut source)
                    _coconut_match_set_name_rules = _coconut_match_temp_26  #151 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #151 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_temp_27[0]  #151 (line in Coconut source)
                        _coconut_match_set_name_port = _coconut_match_temp_27[1]  #151 (line in Coconut source)
                        _coconut_match_set_name_no_server = _coconut_match_temp_27[2]  #151 (line in Coconut source)
                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                            _coconut_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)
                host = _coconut_match_set_name_host  #151 (line in Coconut source)
                port = _coconut_match_set_name_port  #151 (line in Coconut source)
                no_server = _coconut_match_set_name_no_server  #151 (line in Coconut source)
                config = _coconut_match_set_name_config  #151 (line in Coconut source)
                logger = _coconut_match_set_name_logger  #151 (line in Coconut source)
                rules = _coconut_match_set_name_rules  #151 (line in Coconut source)

                return _coconut_tail_call_of(_well)(  #151 (line in Coconut source)
                    Commands.watch(config, logger, host, port, not no_server, rules))  #152 (line in Coconut source)



        if _coconut_match_check_0 is False:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _invoke', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)




@_coconut_tco  #156 (line in Coconut source)
def _well(io: IO[T.Any]) -> IO[ExitCode]:  #156 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(io, IO(lambda: ExitSuccess()))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_well)  #156 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def defaultParser(config: Configuration) -> IO[Options]:  #159 (line in Coconut source)
    """
    defaultParser :: Configuration -> IO Options
    -- from the command line
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(getProgName.__bind__)(  #164 (line in Coconut source)
        lambda name: customExecParser(defaultParserPrefs, defaultParserInfo(config, name)))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultParser)  #159 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def defaultParserPure(config: Configuration, args: _coconut.typing.Sequence[str]) -> ParserResult[Options]:  #169 (line in Coconut source)
    """
    defaultParserPure :: Configuration -> [String] -> ParserResult Options
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(execParserPure)(defaultParserPrefs, defaultParserInfo(config), args)  #173 (line in Coconut source)


#: defaultParserPrefs :: ParserPrefs
if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultParserPure)  #169 (line in Coconut source)


defaultParserPrefs: ParserPrefs = prefs(showHelpOnError)  #177 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #177 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def defaultParserInfo(config: Configuration, name: str="site") -> ParserInfo[Options]:  #180 (line in Coconut source)
    """
    defaultParserInfo :: Configuration -> ParserInfo Options
    -- where the name is the program's, for its help
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(info)(helper.__ap__(optionParser(config)), (mappend)(fullDesc, progDesc(  #185 (line in Coconut source)
        f"{name} - Static site compiler created with Hakyll")))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultParserInfo)  #180 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def optionParser(config: Configuration) -> Parser[Options]:  #190 (line in Coconut source)
    """
    optionParser :: Configuration -> Parser Options
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(liftA2)(  #194 (line in Coconut source)
        Options,  #195 (line in Coconut source)
        switch(_all(long("verbose"), short("v"), help("Run in verbose mode"))),  #196 (line in Coconut source)
        commandParser(config))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionParser)  #190 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def commandParser(config: Configuration) -> Parser[Command]:  #201 (line in Coconut source)
    """
    commandParser :: Configuration -> Parser Command
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(subparser)(_all(*(  #205 (line in Coconut source)
        command(name, info(helper.__ap__(parser), mod))  #206 (line in Coconut source)
        for name, parser, mod in defaultCommands(config))))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commandParser)  #201 (line in Coconut source)


def _all(*mods: T.Any) -> T.Any:  #211 (line in Coconut source)
    return reduce(mappend, mods)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all)  #211 (line in Coconut source)


def defaultCommands(config: Configuration) -> T.List[(_coconut.typing.Tuple[str, Parser[Command], T.Any])]:  #214 (line in Coconut source)
    """
    defaultCommands :: Configuration -> [(String, Parser Command, InfoMod a)]
    """  #217 (line in Coconut source)
    _coconut_where_port_0 = option(auto, _all(  #245 (line in Coconut source)
        long("port"), help("Port to listen on"), value(config.previewPort)))  #246 (line in Coconut source)
    _coconut_where_host_0 = strOption(_all(  #248 (line in Coconut source)
        long("host"), help("Host to bind on"), value(config.previewHost)))  #249 (line in Coconut source)


    return [  #218 (line in Coconut source)
        ("build", flag(RunModeNormal(), RunModePrintOutOfDate(), _all(  #219 (line in Coconut source)
            long("dry-run"), help("Don't build, only print out-of-date items")  #220 (line in Coconut source)
        )).__fmap__(Build), _described("Generate the site")),  #221 (line in Coconut source)
        ("check", switch(_all(  #222 (line in Coconut source)
            long("internal-links"), help("Check internal links only")  #223 (line in Coconut source)
        )).__fmap__(Check), _described("Validate the site output")),  #224 (line in Coconut source)
        ("clean", _only(Clean()), _described("Clean up and remove cache")),  #225 (line in Coconut source)
        ("deploy", _only(Deploy()), _described("Upload/deploy your site")), (  #226 (line in Coconut source)
            "preview",  #228 (line in Coconut source)
            _coconut_where_port_0.__fmap__(Preview),  #229 (line in Coconut source)
            _described("[DEPRECATED] Please use the watch command")),  #230 (line in Coconut source)
        ("rebuild", _only(Rebuild()), _described("Clean and build again")),  #232 (line in Coconut source)
        ("server", liftA2(Server, _coconut_where_host_0, _coconut_where_port_0), _described("Start a preview server")), (  #233 (line in Coconut source)
            "watch",  #235 (line in Coconut source)
            liftA2(lambda a, b: _coconut_partial(Watch, a, b), _coconut_where_host_0, _coconut_where_port_0).__ap__(switch(_all(  #236 (line in Coconut source)
                long("no-server"), help("Disable the built-in web server")))),  #237 (line in Coconut source)
            _described(  #239 (line in Coconut source)
                "Autocompile on changes and start a preview server.  "  #240 (line in Coconut source)
                + "You can watch and recompile without running a server with --no-server."))]  #241 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultCommands)  #214 (line in Coconut source)


def _only(wanted: Command) -> Parser[Command]:  #253 (line in Coconut source)
    return T.cast(T.Any, Parser).__pure__(wanted)  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #253 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _described(text: str) -> T.Any:  #256 (line in Coconut source)
    return _coconut_tail_call_of((mappend))(fullDesc, progDesc(text))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_described)  #256 (line in Coconut source)


__all__ = [  #259 (line in Coconut source)
    "Command",  #260 (line in Coconut source)
    "Build",  #261 (line in Coconut source)
    "Check",  #262 (line in Coconut source)
    "Clean",  #263 (line in Coconut source)
    "Deploy",  #264 (line in Coconut source)
    "Preview",  #265 (line in Coconut source)
    "Rebuild",  #266 (line in Coconut source)
    "Server",  #267 (line in Coconut source)
    "Watch",  #268 (line in Coconut source)
    "Options",  #269 (line in Coconut source)
    "hakyll",  #270 (line in Coconut source)
    "hakyllWith",  #271 (line in Coconut source)
    "hakyllWithArgs",  #272 (line in Coconut source)
    "hakyllWithExitCode",  #273 (line in Coconut source)
    "hakyllWithExitCodeAndArgs",  #274 (line in Coconut source)
    "defaultParser",  #275 (line in Coconut source)
    "defaultParserPure",  #276 (line in Coconut source)
    "defaultParserPrefs",  #277 (line in Coconut source)
    "defaultParserInfo",  #278 (line in Coconut source)
    "optionParser",  #279 (line in Coconut source)
    "commandParser",  #280 (line in Coconut source)
    "defaultCommands"]  #281 (line in Coconut source)
