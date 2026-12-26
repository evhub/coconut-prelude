#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf088679b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/Redis/Commands/Scripting.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Commands.Scripting: running Lua scripts and functions on the
server.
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #7 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #7 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #8 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #9 (line in Coconut source)
from prelude.Database.Redis.Types import flag  #9 (line in Coconut source)
from prelude.Database.Redis.Types import option  #9 (line in Coconut source)
from prelude.Database.Redis.Types import Status  #9 (line in Coconut source)
from prelude.typevars import TypeForm  #10 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #13 (line in Coconut source)

@_coconut_tco  #22 (line in Coconut source)
def eval(  #13 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_0],  #14 (line in Coconut source)
    script: ByteString,  #15 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #16 (line in Coconut source)
    args: _coconut.typing.Sequence[ByteString]  #17 (line in Coconut source)
    ) -> Returning[_coconut_typevar_A_0]:  #18 (line in Coconut source)
    """
    eval :: (RedisCtx m f, RedisResult a) => ByteString -> [ByteString] -> [ByteString] -> m (f a)
    -- execute a Lua script server side
    """  #22 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(tp, ["EVAL", script, len(keys), *keys, *args])  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eval)  #13 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #26 (line in Coconut source)

@_coconut_tco  #36 (line in Coconut source)
def evalsha(  #26 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_1],  #27 (line in Coconut source)
    script: ByteString,  #28 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #29 (line in Coconut source)
    args: _coconut.typing.Sequence[ByteString]  #30 (line in Coconut source)
    ) -> Returning[_coconut_typevar_A_1]:  #31 (line in Coconut source)
    """
    evalsha :: (RedisCtx m f, RedisResult a) => ByteString -> [ByteString] -> [ByteString] -> m (f a)
    -- works like eval, but sends the SHA1 hash of the script instead of the script
    --  itself
    """  #36 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(tp, ["EVALSHA", script, len(keys), *keys, *args])  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evalsha)  #26 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #40 (line in Coconut source)

@_coconut_tco  #49 (line in Coconut source)
def fcall(  #40 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_2],  #41 (line in Coconut source)
    functionName: ByteString,  #42 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #43 (line in Coconut source)
    args: _coconut.typing.Sequence[ByteString]  #44 (line in Coconut source)
    ) -> Returning[_coconut_typevar_A_2]:  #45 (line in Coconut source)
    """
    fcall :: (RedisCtx m f, RedisResult a) => ByteString -> [ByteString] -> [ByteString] -> m (f a)
    -- invokes a function
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(tp, ["FCALL", functionName, len(keys), *keys, *args])  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fcall)  #40 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #53 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def fcallReadonly(  #53 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_3],  #54 (line in Coconut source)
    functionName: ByteString,  #55 (line in Coconut source)
    keys: _coconut.typing.Sequence[ByteString],  #56 (line in Coconut source)
    args: _coconut.typing.Sequence[ByteString]  #57 (line in Coconut source)
    ) -> Returning[_coconut_typevar_A_3]:  #58 (line in Coconut source)
    """
    fcallReadonly :: (RedisCtx m f, RedisResult a) => ByteString -> [ByteString] -> [ByteString] -> m (f a)
    -- invokes a read-only function
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(tp, ["FCALL_RO", functionName, len(keys), *keys, *args])  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fcallReadonly)  #53 (line in Coconut source)


class _coconut_union_DebugMode(_coconut.union_base):  #66 (line in Coconut source)
    """
    data DebugMode = Yes | Sync | No
    """  #69 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    if TYPE_CHECKING:  #66 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Yes], _coconut.typing.Type[Sync], _coconut.typing.Type[No]], ...]]'  #66 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DebugMode]]'  #66 (line in Coconut source)
    else:  #66 (line in Coconut source)
        _coconut_union_variants = ('Yes', 'Sync', 'No')  #66 (line in Coconut source)

    if TYPE_CHECKING:  #75 (line in Coconut source)
        def __encode__(self: DebugMode) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #75 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #75 (line in Coconut source)
                if _coconut.isinstance(self, Yes) or _coconut.isinstance(self, Sync) or _coconut.isinstance(self, No):  #75 (line in Coconut source)
                    pass  #75 (line in Coconut source)
                else:  #75 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #75 (line in Coconut source)
            if _coconut.isinstance(self, Yes):  #77 (line in Coconut source)
                return b"YES"  #77 (line in Coconut source)
            if _coconut.isinstance(self, Sync):  #78 (line in Coconut source)
                return b"SYNC"  #78 (line in Coconut source)
            if _coconut.isinstance(self, No):  #79 (line in Coconut source)
                return b"NO"  #79 (line in Coconut source)


            #: functionHelp :: RedisCtx m f => m (f [ByteString])
            #:  -- returns helpful text about FUNCTION subcommands
            raise _coconut.NotImplementedError  #75 (line in Coconut source)
    else:  #75 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #75 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #75 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #75 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #75 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #75 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #75 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #75 (line in Coconut source)
            if not _coconut_match_check_0:  #77 (line in Coconut source)
                if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #77 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Yes):  #77 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Yes and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Yes, 'Yes', 0)  #77 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #77 (line in Coconut source)
                            if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                _coconut_match_check_0 = True  #77 (line in Coconut source)
                if _coconut_match_check_0:  #77 (line in Coconut source)

                    return b"YES"  #77 (line in Coconut source)

            if not _coconut_match_check_0:  #78 (line in Coconut source)
                if _coconut_match_args_len == 1:  #78 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #78 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Sync):  #78 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Sync and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, Sync, 'Sync', 0)  #78 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #78 (line in Coconut source)
                            if not _coconut_match_kwargs:  #78 (line in Coconut source)
                                _coconut_match_check_0 = True  #78 (line in Coconut source)
                if _coconut_match_check_0:  #78 (line in Coconut source)

                    return b"SYNC"  #78 (line in Coconut source)

            if not _coconut_match_check_0:  #79 (line in Coconut source)
                if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #79 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, No):  #79 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is No and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, No, 'No', 0)  #79 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #79 (line in Coconut source)
                            if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                _coconut_match_check_0 = True  #79 (line in Coconut source)
                if _coconut_match_check_0:  #79 (line in Coconut source)

                    return b"NO"  #79 (line in Coconut source)





            if _coconut_match_check_0 is False:  #75 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #75 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #66 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DebugMode = _coconut.class_named(_coconut_py_str('DebugMode'))(_coconut_union_DebugMode)  #66 (line in Coconut source)
class Yes(_coconut_union_DebugMode, _coconut.collections.namedtuple("Yes", ()), _coconut.union_variant):  #70 (line in Coconut source)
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

class Sync(_coconut_union_DebugMode, _coconut.collections.namedtuple("Sync", ()), _coconut.union_variant):  #71 (line in Coconut source)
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

class No(_coconut_union_DebugMode, _coconut.collections.namedtuple("No", ()), _coconut.union_variant):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    _coconut_is_data = True  #72 (line in Coconut source)
    __match_args__ = ()  #72 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #72 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #72 (line in Coconut source)
    def __eq__(self, other):  #72 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #72 (line in Coconut source)
    def __hash__(self):  #72 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #72 (line in Coconut source)
    if not TYPE_CHECKING:  #72 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #72 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #72 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #72 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #72 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #72 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #72 (line in Coconut source)


if TYPE_CHECKING:  #66 (line in Coconut source)
    DebugMode = Yes | Sync | No  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    _coconut_union_DebugMode.__union_variants__ = (Yes, Sync, No)  #66 (line in Coconut source)
    _coconut_union_DebugMode.__union__ = _coconut_union_DebugMode  #66 (line in Coconut source)
    DebugMode = _coconut_union_DebugMode  #66 (line in Coconut source)

_coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bytes]  #84 (line in Coconut source)
functionHelp: Returning[_coconut.typing.Sequence[bytes]] = sendRequest(_coconut.Annotated['_coconut.typing.Sequence[bytes]', _coconut_type_expr_0], ["FUNCTION", "HELP"])  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)


class FunctionListOpts(_coconut.NamedTuple("FunctionListOpts", [("functionListLibraryName", 'Maybe[ByteString]'), ("functionListWithCode", 'bool')])):  #87 (line in Coconut source)
    """
    data FunctionListOpts = FunctionListOpts {..}
    """  #93 (line in Coconut source)


    #: defaultFunctionListOpts :: FunctionListOpts
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('functionListLibraryName', 'functionListWithCode')  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        functionListLibraryName: Maybe[ByteString]  #87 (line in Coconut source)
        functionListWithCode: bool  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (functionListLibraryName, functionListWithCode,) = _coconut.data_field_getters(2)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    def __new__(cls,  #87 (line in Coconut source)
        functionListLibraryName: Maybe[ByteString]=nothing,  #88 (line in Coconut source)
        functionListWithCode: bool=False):  #89 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (functionListLibraryName, functionListWithCode))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #87 (line in Coconut source)
        _field_defaults = {"functionListLibraryName": __new__.__defaults__[0], "functionListWithCode": __new__.__defaults__[1]}  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('functionListLibraryName', 'functionListWithCode'))  #87 (line in Coconut source)

defaultFunctionListOpts: FunctionListOpts = FunctionListOpts()  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def functionListOpts(opts: FunctionListOpts) -> Returning[Reply]:  #100 (line in Coconut source)
    """
    functionListOpts :: RedisCtx m f => FunctionListOpts -> m (f Reply)
    -- returns information about all libraries
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #105 (line in Coconut source)
        Reply, [  #106 (line in Coconut source)
            "FUNCTION",  #108 (line in Coconut source)
            "LIST",  #109 (line in Coconut source)
            *option(opts.functionListLibraryName, "LIBRARYNAME"),  #110 (line in Coconut source)
            *flag(opts.functionListWithCode, "WITHCODE")])  #111 (line in Coconut source)


#: functionList :: RedisCtx m f => m (f Reply)
#:  -- returns information about all libraries
if not TYPE_CHECKING: _coconut_lazy_annotate_def(functionListOpts)  #100 (line in Coconut source)


functionList: Returning[Reply] = functionListOpts(defaultFunctionListOpts)  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def scriptDebug(mode: DebugMode) -> Returning[bool]:  #121 (line in Coconut source)
    """
    scriptDebug :: RedisCtx m f => DebugMode -> m (f Bool)
    -- set the debug mode for executed scripts
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["SCRIPT DEBUG", mode])  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scriptDebug)  #121 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def scriptExists(scripts: _coconut.typing.Sequence[ByteString]) -> Returning[_coconut.typing.Sequence[bool]]:  #129 (line in Coconut source)
    """
    scriptExists :: RedisCtx m f => NonEmpty ByteString -> m (f [Bool])
    -- check existence of scripts in the script cache
    """  #133 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[bool]  #134 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[bool]', _coconut_type_expr_1], ["SCRIPT", "EXISTS", *scripts])  #134 (line in Coconut source)


#: scriptFlush :: RedisCtx m f => m (f Status)
#:  -- remove all the scripts from the script cache
if not TYPE_CHECKING: _coconut_lazy_annotate_def(scriptExists)  #129 (line in Coconut source)


scriptFlush: Returning[Status] = sendRequest(Status, ["SCRIPT", "FLUSH"])  #139 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #139 (line in Coconut source)


#: scriptKill :: RedisCtx m f => m (f Status)
#:  -- kill the script currently in execution
scriptKill: Returning[Status] = sendRequest(Status, ["SCRIPT", "KILL"])  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def scriptLoad(script: ByteString) -> Returning[bytes]:  #147 (line in Coconut source)
    """
    scriptLoad :: RedisCtx m f => ByteString -> m (f ByteString)
    -- load the specified Lua script into the script cache
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bytes, ["SCRIPT", "LOAD", script])  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scriptLoad)  #147 (line in Coconut source)


__all__ = [  #155 (line in Coconut source)
    "eval",  #156 (line in Coconut source)
    "evalsha",  #157 (line in Coconut source)
    "fcall",  #158 (line in Coconut source)
    "fcallReadonly",  #159 (line in Coconut source)
    "DebugMode",  #160 (line in Coconut source)
    "Yes",  #161 (line in Coconut source)
    "Sync",  #162 (line in Coconut source)
    "No",  #163 (line in Coconut source)
    "functionHelp",  #164 (line in Coconut source)
    "FunctionListOpts",  #165 (line in Coconut source)
    "defaultFunctionListOpts",  #166 (line in Coconut source)
    "functionListOpts",  #167 (line in Coconut source)
    "functionList",  #168 (line in Coconut source)
    "scriptDebug",  #169 (line in Coconut source)
    "scriptExists",  #170 (line in Coconut source)
    "scriptFlush",  #171 (line in Coconut source)
    "scriptKill",  #172 (line in Coconut source)
    "scriptLoad"]  #173 (line in Coconut source)
