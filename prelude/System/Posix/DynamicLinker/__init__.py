#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x69ebcf97

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/System/Posix/DynamicLinker/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Posix.DynamicLinker: C's libraries, whose functions are ctypes' here:
    from prelude.System.Posix.DynamicLinker import RTLD_NOW, dlsym, withDL
    withDL("libm.so.6", [RTLD_NOW()], lib => dlsym(lib, "abs"))
Set a function's argtypes and restype if they aren't ints.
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



import ctypes as _ctypes  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.ioerror import OtherError  #12 (line in Coconut source)
from prelude.base.ioerror import ioeSetErrorString  #12 (line in Coconut source)
from prelude.base.ioerror import mkIOError  #12 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Control.Exception import bracket  #18 (line in Coconut source)
from prelude.System.Posix.DynamicLinker.Prim import DL  #19 (line in Coconut source)
from prelude.System.Posix.DynamicLinker.Prim import DLHandle  #19 (line in Coconut source)
from prelude.System.Posix.DynamicLinker.Prim import Default  #19 (line in Coconut source)
from prelude.System.Posix.DynamicLinker.Prim import Next  #19 (line in Coconut source)
from prelude.System.Posix.DynamicLinker.Prim import Null  #19 (line in Coconut source)
from prelude.System.Posix.DynamicLinker.Prim import RTLD_GLOBAL  #19 (line in Coconut source)
from prelude.System.Posix.DynamicLinker.Prim import RTLD_LAZY  #19 (line in Coconut source)
from prelude.System.Posix.DynamicLinker.Prim import RTLD_LOCAL  #19 (line in Coconut source)
from prelude.System.Posix.DynamicLinker.Prim import RTLD_NOW  #19 (line in Coconut source)
from prelude.System.Posix.DynamicLinker.Prim import RTLDFlags  #19 (line in Coconut source)
from prelude.System.Posix.DynamicLinker.Prim import packRTLDFlags  #19 (line in Coconut source)

#: what dlerror says
_last_error: T.List[str] = ["",]  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)


def _noted(location: str, name: str, func: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #37 (line in Coconut source)
    """Calls func, and notes what goes wrong for dlerror."""  #38 (line in Coconut source)
    try:  #39 (line in Coconut source)
        return func()  #40 (line in Coconut source)
    except (OSError, AttributeError) as e:  #41 (line in Coconut source)
        _last_error[0] = str(e)  # NOQA (as C's library does)  #42 (line in Coconut source)
        raise ioeSetErrorString(  #43 (line in Coconut source)
            mkIOError(OtherError(), location, nothing, Just(name)), str(e)  #44 (line in Coconut source)
            ) from e  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_noted)  #37 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def dlopen(path: str, flags: _coconut.typing.Iterable[RTLDFlags]) -> IO[DL]:  #48 (line in Coconut source)
    """
    dlopen :: FilePath -> [RTLDFlags] -> IO DL
    -- "" is the program itself
    """  #52 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _noted(  #53 (line in Coconut source)
        "dlopen",  #54 (line in Coconut source)
        path,  #55 (line in Coconut source)
        lambda: DLHandle(_ctypes.CDLL(path or None, mode=packRTLDFlags(flags)))))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dlopen)  #48 (line in Coconut source)


if TYPE_CHECKING:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    def _library(dl: DL) -> T.Any:  #60 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, DLHandle, 'DLHandle', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Next, 'Next', 0)  # type: _coconut_matched_fields  #63 (line in Coconut source)
        if _coconut.isinstance(dl, DLHandle):  #62 (line in Coconut source)
            library = _coconut.data_fields_tuple(_coconut.fields_of(DLHandle)(dl))[0]  #62 (line in Coconut source)
            return library  #62 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Next, _coconut.typing.cast(Next, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #63 (line in Coconut source)
        if _coconut.is_instance(dl, _coconut_case_instance_0):  #63 (line in Coconut source)
            raise AttributeError("RTLD_NEXT is only for libraries")  #64 (line in Coconut source)
        return _ctypes.CDLL(None)  #65 (line in Coconut source)


else:  #60 (line in Coconut source)
    @_coconut_tco  #60 (line in Coconut source)
    @_coconut_match_params('1 dl', {"dl": 'DL', "return": 'T.Any'})  #60 (line in Coconut source)
    def _library(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #60 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #60 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #60 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #60 (line in Coconut source)
        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, DLHandle if TYPE_CHECKING or _coconut_type(DLHandle) is _coconut_type else _coconut_checkable(DLHandle)):  #62 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, DLHandle, 'DLHandle', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #62 (line in Coconut source)
                        _coconut_match_set_name_library = _coconut_match_temp_1[0]  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #62 (line in Coconut source)
                        _coconut_match_check_0 = None  #62 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, DLHandle, 'DLHandle', 1, ())  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)
                library = _coconut_match_set_name_library  #62 (line in Coconut source)

                return library  #62 (line in Coconut source)

        if not _coconut_match_check_0:  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Next if TYPE_CHECKING or _coconut_type(Next) is _coconut_type else _coconut_checkable(Next)):  #63 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Next, 'Next', 0)  # type: _coconut_matched_fields  #63 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #63 (line in Coconut source)
                        _coconut_match_check_0 = None  #63 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Next, 'Next', 0, ())  #63 (line in Coconut source)
            if _coconut_match_check_0:  #63 (line in Coconut source)

                raise AttributeError("RTLD_NEXT is only for libraries")  #64 (line in Coconut source)

        if not _coconut_match_check_0:  #65 (line in Coconut source)
            if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                if not _coconut_match_kwargs:  #65 (line in Coconut source)
                    _coconut_match_check_0 = True  #65 (line in Coconut source)
            if _coconut_match_check_0:  #65 (line in Coconut source)

                return _coconut_tail_call_of(_ctypes.CDLL)(None)  #65 (line in Coconut source)



        if not _coconut_match_check_0:  #60 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _library', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #60 (line in Coconut source)




@_coconut_tco  #68 (line in Coconut source)
def dlsym(dl: DL, name: str) -> IO[T.Any]:  #68 (line in Coconut source)
    """
    dlsym :: DL -> String -> IO (FunPtr a)
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _noted("dlsym", name, lambda: _library(dl)[name]))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dlsym)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def dlclose(_dl: DL) -> IO[Unit]:  #75 (line in Coconut source)
    """
    dlclose :: DL -> IO ()
    -- does nothing: functions of the library may still be around, so Python
    --  never closes one
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #81 (line in Coconut source)


#: dlerror :: IO String
#: -- what went wrong last
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dlclose)  #75 (line in Coconut source)


dlerror: IO[str] = IO(lambda: _last_error[0])  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #89 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def withDL(path: str, flags: _coconut.typing.Iterable[RTLDFlags], func: _coconut.typing.Callable[[DL], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #89 (line in Coconut source)
    """
    withDL :: FilePath -> [RTLDFlags] -> (DL -> IO a) -> IO a
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(dlopen(path, flags), dlclose, func)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDL)  #89 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def withDL_(path: str, flags: _coconut.typing.Iterable[RTLDFlags], func: _coconut.typing.Callable[[DL], IO[T.Any]]) -> IO[Unit]:  #96 (line in Coconut source)
    """
    withDL_ :: FilePath -> [RTLDFlags] -> (DL -> IO a) -> IO ()
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(withDL(path, flags, func).__fmap__)(const(()))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withDL_)  #96 (line in Coconut source)


def undl(dl: DL) -> _coconut.typing.Optional[int]:  #103 (line in Coconut source)
    """
    undl :: DL -> Ptr ()
    -- the library's address
    """  #107 (line in Coconut source)
    return dl.library._handle if (isinstance)(dl, DLHandle) else None  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(undl)  #103 (line in Coconut source)


__all__ = [  #111 (line in Coconut source)
    "DL",  #112 (line in Coconut source)
    "DLHandle",  #113 (line in Coconut source)
    "Default",  #114 (line in Coconut source)
    "Next",  #115 (line in Coconut source)
    "Null",  #116 (line in Coconut source)
    "RTLD_GLOBAL",  #117 (line in Coconut source)
    "RTLD_LAZY",  #118 (line in Coconut source)
    "RTLD_LOCAL",  #119 (line in Coconut source)
    "RTLD_NOW",  #120 (line in Coconut source)
    "RTLDFlags",  #121 (line in Coconut source)
    "dlerror",  #122 (line in Coconut source)
    "dlopen",  #123 (line in Coconut source)
    "dlsym",  #124 (line in Coconut source)
    "dlclose",  #125 (line in Coconut source)
    "withDL",  #126 (line in Coconut source)
    "withDL_",  #127 (line in Coconut source)
    "undl"]  #128 (line in Coconut source)
