#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd61bedca

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/GRPC/Spec/TraceContext.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Spec.TraceContext (the grpc-spec package): which part of which
trace a request belongs to, in the binary form that OpenCensus has for it.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.deriving import Ord  #8 (line in Coconut source)
from prelude.base.deriving import Read  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)


@deriving(Ord, Read)  #12 (line in Coconut source)
class TraceContext(_coconut.NamedTuple("TraceContext", [("traceContextTraceId", 'Maybe[bytes]'), ("traceContextSpanId", 'Maybe[bytes]'), ("traceContextOptions", 'Maybe[bool]')])):  #13 (line in Coconut source)
    """
    data TraceContext = TraceContext {
        traceContextTraceId :: Maybe TraceId,       -- 16 bytes
        traceContextSpanId :: Maybe SpanId,         -- 8 bytes
        traceContextOptions :: Maybe TraceOptions   -- whether it's sampled
    }
    """  #24 (line in Coconut source)
    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('traceContextTraceId', 'traceContextSpanId', 'traceContextOptions')  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        traceContextTraceId: Maybe[bytes]  #13 (line in Coconut source)
        traceContextSpanId: Maybe[bytes]  #13 (line in Coconut source)
        traceContextOptions: Maybe[bool]  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (traceContextTraceId, traceContextSpanId, traceContextOptions,) = _coconut.data_field_getters(3)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)
    def __new__(cls,  #13 (line in Coconut source)
        traceContextTraceId: Maybe[bytes]=nothing,  #14 (line in Coconut source)
        traceContextSpanId: Maybe[bytes]=nothing,  #15 (line in Coconut source)
        traceContextOptions: Maybe[bool]=nothing):  #16 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (traceContextTraceId, traceContextSpanId, traceContextOptions))  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #13 (line in Coconut source)
        _field_defaults = {"traceContextTraceId": __new__.__defaults__[0], "traceContextSpanId": __new__.__defaults__[1], "traceContextOptions": __new__.__defaults__[2]}  #13 (line in Coconut source)
    __record_syntax__ = True  #25 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('traceContextTraceId', 'traceContextSpanId', 'traceContextOptions'))  #25 (line in Coconut source)

_FIELDS: T.Tuple[(_coconut.typing.Tuple[str, int]), ...] = (  #28 (line in Coconut source)
    ("traceContextTraceId", 16), ("traceContextSpanId", 8), ("traceContextOptions", 1))  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)


def buildTraceContext(context: TraceContext) -> bytes:  #33 (line in Coconut source)
    """
    buildTraceContext :: TraceContext -> ByteString
    """  #36 (line in Coconut source)
    return b"\0" + b"".join([  #37 (line in Coconut source)
        bytes([i, *([int(field.x),] if (_coconut.isinstance)(field.x, bool) else field.x)])  #38 (line in Coconut source)
        for i, field in enumerate(context)  #39 (line in Coconut source)
        if (isinstance)(field, Just)])  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildTraceContext)  #33 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def parseTraceContext(value: bytes) -> Either[str, TraceContext]:  #44 (line in Coconut source)
    """
    parseTraceContext :: ByteString -> Either String TraceContext
    """  #47 (line in Coconut source)
    if value[:1] == b"\0":  #50 (line in Coconut source)
        return _coconut_tail_call_of(_with_fields)(value[1:], TraceContext())  #49 (line in Coconut source)
    return _coconut_tail_call_of(Left)(f"Invalid version {list(value[:1])}")  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTraceContext)  #44 (line in Coconut source)


if TYPE_CHECKING:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def _with_fields(value: bytes, context: TraceContext) -> Either[str, TraceContext]:  #55 (line in Coconut source)

        if _coconut.bool():  #57 (line in Coconut source)
            return Right(context)  #57 (line in Coconut source)
        if value[0] >= len(_FIELDS):  #58 (line in Coconut source)
            return Left(  #58 (line in Coconut source)
                f"Invalid fieldId {value[0]}")  #59 (line in Coconut source)
        name, size = _FIELDS[value[0]]  #62 (line in Coconut source)
        field = value[1:size + 1]  #63 (line in Coconut source)
        if len(field) < size:  #64 (line in Coconut source)
            return Left(f"Not enough bytes for {name}")  #65 (line in Coconut source)
        if getattr(context, name) != nothing:  #66 (line in Coconut source)
            return Left(f"Multiple fields {name}")  #67 (line in Coconut source)
        return _with_fields(value[size + 1:], context._replace(**{  #68 (line in Coconut source)
            name: Just(field if size > 1 else field != b"\0")}))  #69 (line in Coconut source)


else:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    @_coconut_match_params('0 value, context', {"value": 'bytes', "context": 'TraceContext', "return": 'Either[str, TraceContext]'})  #55 (line in Coconut source)
    def _with_fields(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)

        while True:  #55 (line in Coconut source)
            _coconut_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #55 (line in Coconut source)
            if not _coconut_match_check_0:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("context" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                    if _coconut_match_args[0] == b"":  #57 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("context")  #57 (line in Coconut source)
                        _coconut_match_set_name_context = _coconut_match_temp_0  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    context = _coconut_match_set_name_context  #57 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(context)  #57 (line in Coconut source)

            if not _coconut_match_check_0:  #58 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("context" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #58 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("context")  #58 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_1  #58 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_temp_2  #58 (line in Coconut source)
                    if not _coconut_match_kwargs:  #58 (line in Coconut source)
                        _coconut_match_check_0 = True  #58 (line in Coconut source)
                if _coconut_match_check_0:  #58 (line in Coconut source)
                    value = _coconut_match_set_name_value  #58 (line in Coconut source)
                    context = _coconut_match_set_name_context  #58 (line in Coconut source)
                    if value[0] >= len(_FIELDS):  #58 (line in Coconut source)

                        return _coconut_tail_call_of(Left)(  #58 (line in Coconut source)
                            f"Invalid fieldId {value[0]}")  #59 (line in Coconut source)
                    else:  #58 (line in Coconut source)
                        _coconut_match_check_0 = False  #58 (line in Coconut source)

            if not _coconut_match_check_0:  #61 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #61 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("context" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #61 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("context")  #61 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_3  #61 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_temp_4  #61 (line in Coconut source)
                    if not _coconut_match_kwargs:  #61 (line in Coconut source)
                        _coconut_match_check_0 = True  #61 (line in Coconut source)
                if _coconut_match_check_0:  #61 (line in Coconut source)
                    value = _coconut_match_set_name_value  #61 (line in Coconut source)
                    context = _coconut_match_set_name_context  #61 (line in Coconut source)

                    name, size = _FIELDS[value[0]]  #62 (line in Coconut source)
                    field = value[1:size + 1]  #63 (line in Coconut source)
                    if len(field) < size:  #64 (line in Coconut source)
                        return _coconut_tail_call_of(Left)(f"Not enough bytes for {name}")  #65 (line in Coconut source)
                    if getattr(context, name) != nothing:  #66 (line in Coconut source)
                        return _coconut_tail_call_of(Left)(f"Multiple fields {name}")  #67 (line in Coconut source)
                    try:  #68 (line in Coconut source)
                        _coconut_tre_check_0 = _with_fields is _coconut_recursive_func_0  #68 (line in Coconut source)
                    except _coconut.NameError:  #68 (line in Coconut source)
                        _coconut_tre_check_0 = False  #68 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #68 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (value[size + 1:], context._replace(**{  #68 (line in Coconut source)
                            name: Just(field if size > 1 else field != b"\0")}),), {}  #69 (line in Coconut source)
                        continue  #68 (line in Coconut source)
                    else:  #68 (line in Coconut source)
                        return _coconut_tail_call_of(_with_fields)(value[size + 1:], context._replace(**{  #68 (line in Coconut source)
                            name: Just(field if size > 1 else field != b"\0")}))  #69 (line in Coconut source)




            if _coconut_match_check_0 is False:  #55 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _with_fields', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)
            return None  #55 (line in Coconut source)

    _coconut_recursive_func_0 = _with_fields  #55 (line in Coconut source)



__all__ = [  #73 (line in Coconut source)
    "buildTraceContext",  #74 (line in Coconut source)
    "parseTraceContext",  #75 (line in Coconut source)
    "TraceContext"]  #76 (line in Coconut source)
