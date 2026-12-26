#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd0fa4944

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/System/IO/Error/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.IO.Error: IOErrors (Python's OSErrors), their parts, and catching
them.

An IOError is any OSError, or an EOFError (what Python raises at the end
of input). Its error type comes from its class and errno, so
isDoesNotExistError(e) holds for a FileNotFoundError and
isPermissionError(e) for a PermissionError; the IOErrors mkIOError and
userError make are OSErrors of the matching class, so Python code can
catch them as usual. show gives GHC's format, e.g.
"config.ini: openFile: does not exist (No such file or directory)".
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




from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.io import IO  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.base.io import IOError  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.base.io import ioError  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.base.io import userError  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.base.ioerror import IOErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import ioeGetErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import ioeGetErrorString  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import ioeGetLocation  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import ioeGetHandle  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import ioeGetFileName  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import ioeSetErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import ioeSetErrorString  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import ioeSetLocation  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import ioeSetHandle  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import ioeSetFileName  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import mkIOError  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import annotateIOError  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import alreadyExistsErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import doesNotExistErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import alreadyInUseErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import fullErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import eofErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import illegalOperationErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import permissionErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import userErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import resourceVanishedErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isAlreadyExistsErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isDoesNotExistErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isAlreadyInUseErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isFullErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isEOFErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isIllegalOperationErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isPermissionErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isUserErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isResourceVanishedErrorType  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isAlreadyExistsError  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isDoesNotExistError  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isAlreadyInUseError  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isFullError  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isEOFError  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isIllegalOperation  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isPermissionError  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isUserError  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.base.ioerror import isResourceVanishedError  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.Control.Exception import catch  #59 (line in Coconut source)
from prelude.Control.Exception import try_  #59 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def catchIOError(action: IO[_coconut_typevar_A_0], handler: _coconut.typing.Callable[[BaseException], IO[_coconut_typevar_A_0]]) -> IO[_coconut_typevar_A_0]:  #62 (line in Coconut source)
    """
    catchIOError :: IO a -> (IOError -> IO a) -> IO a
    -- catches only IOErrors (OSErrors and EOFErrors)
    """  #66 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def _coconut_lambda_0(e: _coconut.typing.Union[OSError, EOFError]):  #67 (line in Coconut source)
        return _coconut_tail_call_of(handler)(e)  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_coconut": lambda: _coconut, "OSError": lambda: OSError, "EOFError": lambda: EOFError})  #67 (line in Coconut source)



    return _coconut_tail_call_of(catch)(action, _coconut_lambda_0)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchIOError)  #62 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #70 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def tryIOError(action: IO[_coconut_typevar_A_1]) -> IO[Either[BaseException, _coconut_typevar_A_1]]:  #70 (line in Coconut source)
    """
    tryIOError :: IO a -> IO (Either IOError a)
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(try_)(action, (OSError, EOFError))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryIOError)  #70 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #81 (line in Coconut source)
def modifyIOError(func: _coconut.typing.Callable[[BaseException], BaseException], action: IO[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #77 (line in Coconut source)
    """
    modifyIOError :: (IOError -> IOError) -> IO a -> IO a
    -- re-raises any IOError from action, changed by func
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(catchIOError)(action, _coconut_base_compose(func, (ioError, 0, False)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyIOError)  #77 (line in Coconut source)


__all__ = [  #85 (line in Coconut source)
    "IOError",  #86 (line in Coconut source)
    "IOErrorType",  #87 (line in Coconut source)
    "ioError",  #88 (line in Coconut source)
    "userError",  #89 (line in Coconut source)
    "mkIOError",  #90 (line in Coconut source)
    "annotateIOError",  #91 (line in Coconut source)
    "catchIOError",  #92 (line in Coconut source)
    "tryIOError",  #93 (line in Coconut source)
    "modifyIOError",  #94 (line in Coconut source)
    "ioeGetErrorType",  #95 (line in Coconut source)
    "ioeGetErrorString",  #96 (line in Coconut source)
    "ioeGetLocation",  #97 (line in Coconut source)
    "ioeGetHandle",  #98 (line in Coconut source)
    "ioeGetFileName",  #99 (line in Coconut source)
    "ioeSetErrorType",  #100 (line in Coconut source)
    "ioeSetErrorString",  #101 (line in Coconut source)
    "ioeSetLocation",  #102 (line in Coconut source)
    "ioeSetHandle",  #103 (line in Coconut source)
    "ioeSetFileName",  #104 (line in Coconut source)
    "alreadyExistsErrorType",  #105 (line in Coconut source)
    "doesNotExistErrorType",  #106 (line in Coconut source)
    "alreadyInUseErrorType",  #107 (line in Coconut source)
    "fullErrorType",  #108 (line in Coconut source)
    "eofErrorType",  #109 (line in Coconut source)
    "illegalOperationErrorType",  #110 (line in Coconut source)
    "permissionErrorType",  #111 (line in Coconut source)
    "userErrorType",  #112 (line in Coconut source)
    "resourceVanishedErrorType",  #113 (line in Coconut source)
    "isAlreadyExistsErrorType",  #114 (line in Coconut source)
    "isDoesNotExistErrorType",  #115 (line in Coconut source)
    "isAlreadyInUseErrorType",  #116 (line in Coconut source)
    "isFullErrorType",  #117 (line in Coconut source)
    "isEOFErrorType",  #118 (line in Coconut source)
    "isIllegalOperationErrorType",  #119 (line in Coconut source)
    "isPermissionErrorType",  #120 (line in Coconut source)
    "isUserErrorType",  #121 (line in Coconut source)
    "isResourceVanishedErrorType",  #122 (line in Coconut source)
    "isAlreadyExistsError",  #123 (line in Coconut source)
    "isDoesNotExistError",  #124 (line in Coconut source)
    "isAlreadyInUseError",  #125 (line in Coconut source)
    "isFullError",  #126 (line in Coconut source)
    "isEOFError",  #127 (line in Coconut source)
    "isIllegalOperation",  #128 (line in Coconut source)
    "isPermissionError",  #129 (line in Coconut source)
    "isUserError",  #130 (line in Coconut source)
    "isResourceVanishedError"]  #131 (line in Coconut source)
