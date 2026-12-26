#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5bc02142

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/Redis/ManualCommands/Function.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.ManualCommands.Function: libraries of functions on the server.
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



from prelude.base.types import Just  #5 (line in Coconut source)
from prelude.base.types import Maybe  #5 (line in Coconut source)
from prelude.base.types import nothing  #5 (line in Coconut source)
from prelude.Database.Redis.Commands.Server import FlushOpts  #6 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #7 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #7 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #8 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #9 (line in Coconut source)
from prelude.Database.Redis.Types import option  #9 (line in Coconut source)
from prelude.Database.Redis.Types import Status  #9 (line in Coconut source)


class _coconut_union_FunctionRestorePolicy(_coconut.union_base):  #12 (line in Coconut source)
    """
    data FunctionRestorePolicy = FunctionRestoreAppend | FunctionRestoreFlush |
        FunctionRestoreReplace
    """  #16 (line in Coconut source)
    __slots__ = ()  #12 (line in Coconut source)
    if TYPE_CHECKING:  #12 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FunctionRestoreAppend], _coconut.typing.Type[FunctionRestoreFlush], _coconut.typing.Type[FunctionRestoreReplace]], ...]]'  #12 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FunctionRestorePolicy]]'  #12 (line in Coconut source)
    else:  #12 (line in Coconut source)
        _coconut_union_variants = ('FunctionRestoreAppend', 'FunctionRestoreFlush', 'FunctionRestoreReplace')  #12 (line in Coconut source)

    if TYPE_CHECKING:  #22 (line in Coconut source)
        def __encode__(self: FunctionRestorePolicy) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #22 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #22 (line in Coconut source)
                if _coconut.isinstance(self, FunctionRestoreAppend) or _coconut.isinstance(self, FunctionRestoreFlush) or _coconut.isinstance(self, FunctionRestoreReplace):  #22 (line in Coconut source)
                    pass  #22 (line in Coconut source)
                else:  #22 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #22 (line in Coconut source)
            if _coconut.isinstance(self, FunctionRestoreAppend):  #24 (line in Coconut source)
                return b"APPEND"  #24 (line in Coconut source)
            if _coconut.isinstance(self, FunctionRestoreFlush):  #25 (line in Coconut source)
                return b"FLUSH"  #25 (line in Coconut source)
            if _coconut.isinstance(self, FunctionRestoreReplace):  #26 (line in Coconut source)
                return b"REPLACE"  #26 (line in Coconut source)


            raise _coconut.NotImplementedError  #22 (line in Coconut source)
    else:  #22 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #22 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #22 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #22 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #22 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #22 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #22 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #22 (line in Coconut source)
            if not _coconut_match_check_0:  #24 (line in Coconut source)
                if _coconut_match_args_len == 1:  #24 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #24 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, FunctionRestoreAppend):  #24 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is FunctionRestoreAppend and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, FunctionRestoreAppend, 'FunctionRestoreAppend', 0)  #24 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #24 (line in Coconut source)
                            if not _coconut_match_kwargs:  #24 (line in Coconut source)
                                _coconut_match_check_0 = True  #24 (line in Coconut source)
                if _coconut_match_check_0:  #24 (line in Coconut source)

                    return b"APPEND"  #24 (line in Coconut source)

            if not _coconut_match_check_0:  #25 (line in Coconut source)
                if _coconut_match_args_len == 1:  #25 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #25 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, FunctionRestoreFlush):  #25 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is FunctionRestoreFlush and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, FunctionRestoreFlush, 'FunctionRestoreFlush', 0)  #25 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #25 (line in Coconut source)
                            if not _coconut_match_kwargs:  #25 (line in Coconut source)
                                _coconut_match_check_0 = True  #25 (line in Coconut source)
                if _coconut_match_check_0:  #25 (line in Coconut source)

                    return b"FLUSH"  #25 (line in Coconut source)

            if not _coconut_match_check_0:  #26 (line in Coconut source)
                if _coconut_match_args_len == 1:  #26 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #26 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, FunctionRestoreReplace):  #26 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is FunctionRestoreReplace and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, FunctionRestoreReplace, 'FunctionRestoreReplace', 0)  #26 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #26 (line in Coconut source)
                            if not _coconut_match_kwargs:  #26 (line in Coconut source)
                                _coconut_match_check_0 = True  #26 (line in Coconut source)
                if _coconut_match_check_0:  #26 (line in Coconut source)

                    return b"REPLACE"  #26 (line in Coconut source)



            if _coconut_match_check_0 is False:  #22 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #22 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #12 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FunctionRestorePolicy = _coconut.class_named(_coconut_py_str('FunctionRestorePolicy'))(_coconut_union_FunctionRestorePolicy)  #12 (line in Coconut source)
class FunctionRestoreAppend(_coconut_union_FunctionRestorePolicy, _coconut.collections.namedtuple("FunctionRestoreAppend", ()), _coconut.union_variant):  #17 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    _coconut_is_data = True  #17 (line in Coconut source)
    __match_args__ = ()  #17 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #17 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #17 (line in Coconut source)
    def __eq__(self, other):  #17 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #17 (line in Coconut source)
    def __hash__(self):  #17 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #17 (line in Coconut source)
    if not TYPE_CHECKING:  #17 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #17 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #17 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #17 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #17 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #17 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #17 (line in Coconut source)

class FunctionRestoreFlush(_coconut_union_FunctionRestorePolicy, _coconut.collections.namedtuple("FunctionRestoreFlush", ()), _coconut.union_variant):  #18 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ()  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

class FunctionRestoreReplace(_coconut_union_FunctionRestorePolicy, _coconut.collections.namedtuple("FunctionRestoreReplace", ()), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ()  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)


if TYPE_CHECKING:  #12 (line in Coconut source)
    FunctionRestorePolicy = FunctionRestoreAppend | FunctionRestoreFlush | FunctionRestoreReplace  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    _coconut_union_FunctionRestorePolicy.__union_variants__ = (FunctionRestoreAppend, FunctionRestoreFlush, FunctionRestoreReplace)  #12 (line in Coconut source)
    _coconut_union_FunctionRestorePolicy.__union__ = _coconut_union_FunctionRestorePolicy  #12 (line in Coconut source)
    FunctionRestorePolicy = _coconut_union_FunctionRestorePolicy  #12 (line in Coconut source)

@_coconut_tco  #29 (line in Coconut source)
def functionDelete(libraryName: ByteString) -> Returning[Status]:  #29 (line in Coconut source)
    """
    functionDelete :: RedisCtx m f => ByteString -> m (f Status)
    -- deletes a library and its functions
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["FUNCTION", "DELETE", libraryName])  #34 (line in Coconut source)


#: functionDump :: RedisCtx m f => m (f ByteString)
#:  -- dumps all libraries into a serialized binary payload
if not TYPE_CHECKING: _coconut_lazy_annotate_def(functionDelete)  #29 (line in Coconut source)


functionDump: Returning[bytes] = sendRequest(bytes, ["FUNCTION", "DUMP"])  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


#: functionFlush :: RedisCtx m f => m (f Status)
#:  -- deletes all libraries and functions
functionFlush: Returning[Status] = sendRequest(Status, ["FUNCTION", "FLUSH"])  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def functionFlushOpts(opts: FlushOpts) -> Returning[Status]:  #47 (line in Coconut source)
    """
    functionFlushOpts :: RedisCtx m f => FlushOpts -> m (f Status)
    -- deletes all libraries and functions
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["FUNCTION", "FLUSH", opts])  #52 (line in Coconut source)


#: functionKill :: RedisCtx m f => m (f Status)
#:  -- terminates a function during execution
if not TYPE_CHECKING: _coconut_lazy_annotate_def(functionFlushOpts)  #47 (line in Coconut source)


functionKill: Returning[Status] = sendRequest(Status, ["FUNCTION", "KILL"])  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def functionLoad(libraryCode: ByteString) -> Returning[bytes]:  #60 (line in Coconut source)
    """
    functionLoad :: RedisCtx m f => ByteString -> m (f ByteString)
    -- creates a library
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bytes, ["FUNCTION", "LOAD", libraryCode])  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(functionLoad)  #60 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def functionLoadReplace(libraryCode: ByteString) -> Returning[bytes]:  #68 (line in Coconut source)
    """
    functionLoadReplace :: RedisCtx m f => ByteString -> m (f ByteString)
    -- creates a library, replacing an existing one with the same name
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bytes, ["FUNCTION", "LOAD", "REPLACE", libraryCode])  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(functionLoadReplace)  #68 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def functionRestore(  #76 (line in Coconut source)
    payload: ByteString,  #77 (line in Coconut source)
    restorePolicy: Maybe[FunctionRestorePolicy]=nothing  #78 (line in Coconut source)
    ) -> Returning[Status]:  #79 (line in Coconut source)
    """
    functionRestore :: RedisCtx m f => ByteString -> Maybe FunctionRestorePolicy -> m (f Status)
    -- restores all libraries from a payload that functionDump made
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["FUNCTION", "RESTORE", payload, *option(restorePolicy)])  #84 (line in Coconut source)


#: functionStats :: RedisCtx m f => m (f Reply)
#:  -- returns information about a function during execution
if not TYPE_CHECKING: _coconut_lazy_annotate_def(functionRestore)  #76 (line in Coconut source)


functionStats: Returning[Reply] = sendRequest(Reply, ["FUNCTION", "STATS"])  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)


class _coconut_union_FunctionRestoreOpts(_coconut.union_base):  #92 (line in Coconut source)
    """
    data FunctionRestoreOpts = FunctionRestoreDefault | FunctionRestoreWithPolicy
        FunctionRestorePolicy
    """  #96 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    if TYPE_CHECKING:  #92 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FunctionRestoreDefault], _coconut.typing.Type[FunctionRestoreWithPolicy]], ...]]'  #92 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FunctionRestoreOpts]]'  #92 (line in Coconut source)
    else:  #92 (line in Coconut source)
        _coconut_union_variants = ('FunctionRestoreDefault', 'FunctionRestoreWithPolicy')  #92 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_FunctionRestoreOpts = _coconut.class_named(_coconut_py_str('FunctionRestoreOpts'))(_coconut_union_FunctionRestoreOpts)  #92 (line in Coconut source)
class FunctionRestoreDefault(_coconut_union_FunctionRestoreOpts, _coconut.collections.namedtuple("FunctionRestoreDefault", ()), _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ()  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)

class FunctionRestoreWithPolicy(_coconut_union_FunctionRestoreOpts, _coconut.NamedTuple("FunctionRestoreWithPolicy", [("x", 'FunctionRestorePolicy')]), _coconut.union_variant):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('x',)  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        x: FunctionRestorePolicy  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #98 (line in Coconut source)


#: defaultFunctionRestoreOpts :: FunctionRestoreOpts
if TYPE_CHECKING:  #92 (line in Coconut source)
    FunctionRestoreOpts = FunctionRestoreDefault | FunctionRestoreWithPolicy  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    _coconut_union_FunctionRestoreOpts.__union_variants__ = (FunctionRestoreDefault, FunctionRestoreWithPolicy)  #92 (line in Coconut source)
    _coconut_union_FunctionRestoreOpts.__union__ = _coconut_union_FunctionRestoreOpts  #92 (line in Coconut source)
    FunctionRestoreOpts = _coconut_union_FunctionRestoreOpts  #92 (line in Coconut source)

defaultFunctionRestoreOpts: FunctionRestoreOpts = FunctionRestoreDefault()  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def functionRestoreOpts(payload: ByteString, opts: FunctionRestoreOpts) -> Returning[Status]:  #105 (line in Coconut source)
        """
    functionRestoreOpts :: RedisCtx m f => ByteString -> FunctionRestoreOpts -> m (f Status)
    -- restores all libraries from a payload
    """  #105 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #105 (line in Coconut source)
            if _coconut.isinstance(opts, FunctionRestoreDefault) or _coconut.isinstance(opts, FunctionRestoreWithPolicy):  #105 (line in Coconut source)
                pass  #105 (line in Coconut source)
            else:  #105 (line in Coconut source)
                _coconut.match_must_be_total(opts)  #105 (line in Coconut source)
        if _coconut.isinstance(opts, FunctionRestoreDefault):  #111 (line in Coconut source)
            return functionRestore(payload, nothing)  #111 (line in Coconut source)
        if _coconut.isinstance(opts, FunctionRestoreWithPolicy):  #114 (line in Coconut source)
            policy = opts.x  #115 (line in Coconut source)
            return functionRestore(payload, Just(policy))  #115 (line in Coconut source)


        raise _coconut.NotImplementedError  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('2 payload, opts', {"payload": 'ByteString', "opts": 'FunctionRestoreOpts', "return": 'Returning[Status]'})  #105 (line in Coconut source)
    def functionRestoreOpts(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)
        """
    functionRestoreOpts :: RedisCtx m f => ByteString -> FunctionRestoreOpts -> m (f Status)
    -- restores all libraries from a payload
    """  #105 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        if not _coconut_match_check_1:  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("payload" not in _coconut_match_kwargs):  #111 (line in Coconut source)
                _coconut_match_set_name_payload = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, FunctionRestoreDefault):  #111 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is FunctionRestoreDefault and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, FunctionRestoreDefault, 'FunctionRestoreDefault', 0)  #111 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_1 = True  #111 (line in Coconut source)
            if _coconut_match_check_1:  #111 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #111 (line in Coconut source)

                return _coconut_tail_call_of(functionRestore)(payload, nothing)  #111 (line in Coconut source)

        if not _coconut_match_check_1:  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("payload" not in _coconut_match_kwargs):  #112 (line in Coconut source)
                _coconut_match_set_name_payload = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, FunctionRestoreWithPolicy):  #112 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is FunctionRestoreWithPolicy and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, FunctionRestoreWithPolicy, 'FunctionRestoreWithPolicy', 1)  #112 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_policy = _coconut_match_temp_9[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_match_check_1:  #112 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #112 (line in Coconut source)
                policy = _coconut_match_set_name_policy  #112 (line in Coconut source)

                return _coconut_tail_call_of(functionRestore)(payload, Just(policy))  #115 (line in Coconut source)



        if _coconut_match_check_1 is False:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def functionRestoreOpts', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




__all__ = [  #118 (line in Coconut source)
    "FunctionRestorePolicy",  #119 (line in Coconut source)
    "FunctionRestoreAppend",  #120 (line in Coconut source)
    "FunctionRestoreFlush",  #121 (line in Coconut source)
    "FunctionRestoreReplace",  #122 (line in Coconut source)
    "functionDelete",  #123 (line in Coconut source)
    "functionDump",  #124 (line in Coconut source)
    "functionFlush",  #125 (line in Coconut source)
    "functionFlushOpts",  #126 (line in Coconut source)
    "functionKill",  #127 (line in Coconut source)
    "functionLoad",  #128 (line in Coconut source)
    "functionLoadReplace",  #129 (line in Coconut source)
    "functionRestore",  #130 (line in Coconut source)
    "functionStats",  #131 (line in Coconut source)
    "FunctionRestoreOpts",  #132 (line in Coconut source)
    "FunctionRestoreDefault",  #133 (line in Coconut source)
    "FunctionRestoreWithPolicy",  #134 (line in Coconut source)
    "defaultFunctionRestoreOpts",  #135 (line in Coconut source)
    "functionRestoreOpts"]  #136 (line in Coconut source)
