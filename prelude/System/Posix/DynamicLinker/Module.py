#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf12d3b6c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/System/Posix/DynamicLinker/Module.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Posix.DynamicLinker.Module: System.Posix.DynamicLinker, for libraries
that are in a directory of their own.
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
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Data.Maybe import maybe  #11 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import dlclose  #12 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import dlerror  #12 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import dlopen  #12 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import dlsym  #12 (line in Coconut source)
from prelude.System.Posix.DynamicLinker import undl  #12 (line in Coconut source)
from prelude.System.Posix.DynamicLinker.Prim import DL  #13 (line in Coconut source)
from prelude.System.Posix.DynamicLinker.Prim import RTLDFlags  #13 (line in Coconut source)


class Module(_coconut.NamedTuple("Module", [("dl", 'DL')])):  #16 (line in Coconut source)
    """
    newtype Module = Module (Ptr ())
    """  #19 (line in Coconut source)


    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('dl',)  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        dl: DL  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dl,) = _coconut.data_field_getters(1)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dl',))  #16 (line in Coconut source)

@_coconut_tco  #22 (line in Coconut source)
def unModule(module: Module) -> _coconut.typing.Optional[int]:  #22 (line in Coconut source)
    """
    unModule :: Module -> Ptr ()
    """  #25 (line in Coconut source)
    return _coconut_tail_call_of(undl)(module.dl)  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unModule)  #22 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def moduleOpen(path: str, flags: _coconut.typing.Iterable[RTLDFlags]) -> IO[Module]:  #29 (line in Coconut source)
    """
    moduleOpen :: String -> [RTLDFlags] -> IO Module
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(dlopen(path, flags).__fmap__)(Module)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moduleOpen)  #29 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def moduleSymbol(module: Module, name: str) -> IO[T.Any]:  #36 (line in Coconut source)
    """
    moduleSymbol :: Module -> String -> IO (FunPtr a)
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(dlsym)(module.dl, name)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(moduleSymbol)  #36 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def moduleClose(module: Module) -> IO[Unit]:  #43 (line in Coconut source)
    """
    moduleClose :: Module -> IO ()
    """  #46 (line in Coconut source)
    return _coconut_tail_call_of(dlclose)(module.dl)  #47 (line in Coconut source)


#: moduleError :: IO String
if not TYPE_CHECKING: _coconut_lazy_annotate_def(moduleClose)  #43 (line in Coconut source)


moduleError: IO[str] = dlerror  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #54 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def withModule(  #54 (line in Coconut source)
    directory: Maybe[str],  #55 (line in Coconut source)
    name: str,  #56 (line in Coconut source)
    flags: _coconut.typing.Iterable[RTLDFlags],  #57 (line in Coconut source)
    func: _coconut.typing.Callable[[Module], IO[_coconut_typevar_A_0]]  #58 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #59 (line in Coconut source)
    """
    withModule :: Maybe String -> String -> [RTLDFlags] -> (Module -> IO a) -> IO a
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(moduleOpen(  #63 (line in Coconut source)
        maybe(name, _coconut_complex_partial(_os.path.join, {1: name}, 2, ()), directory), flags  #64 (line in Coconut source)
        ).__bind__)(func)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withModule)  #54 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def withModule_(  #68 (line in Coconut source)
    directory: Maybe[str],  #69 (line in Coconut source)
    name: str,  #70 (line in Coconut source)
    flags: _coconut.typing.Iterable[RTLDFlags],  #71 (line in Coconut source)
    func: _coconut.typing.Callable[[Module], IO[T.Any]]  #72 (line in Coconut source)
    ) -> IO[Unit]:  #73 (line in Coconut source)
    """
    withModule_ :: Maybe String -> String -> [RTLDFlags] -> (Module -> IO a) -> IO ()
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(withModule(directory, name, flags, func).__fmap__)(const(()))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withModule_)  #68 (line in Coconut source)


__all__ = [  #80 (line in Coconut source)
    "Module",  #81 (line in Coconut source)
    "moduleClose",  #82 (line in Coconut source)
    "moduleError",  #83 (line in Coconut source)
    "moduleOpen",  #84 (line in Coconut source)
    "moduleSymbol",  #85 (line in Coconut source)
    "unModule",  #86 (line in Coconut source)
    "withModule",  #87 (line in Coconut source)
    "withModule_"]  #88 (line in Coconut source)
