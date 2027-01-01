#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3fae755a

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Data/Avro/Encoding/ToAvro.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Avro.Encoding.ToAvro (the avro package): values as Avro's bytes, given the
schema to write them with. A data type is a record, by the names of its fields,
and so is any mapping that has them.

A type of your own can be written in another way with __toAvro__, which gives
something that can be written with the schema instead:

    data Celsius(degrees: float):
        def __toAvro__(self, _schema: Schema) -> float = self.degrees
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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



import collections.abc as _abc  #13 (line in Coconut source)
from struct import error as _struct_error  #14 (line in Coconut source)
from struct import pack as _pack  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.classes import Polymorphic  #17 (line in Coconut source)
from prelude.base.foldable import toList  #18 (line in Coconut source)
from prelude.base.instances import defines  #19 (line in Coconut source)
from prelude.base.instances import method  #19 (line in Coconut source)
from prelude.base.newtype import Wrapper  #20 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Left  #21 (line in Coconut source)
from prelude.base.types import Nothing  #21 (line in Coconut source)
from prelude.base.types import Right  #21 (line in Coconut source)
from prelude.Data.Avro.Internal.Logical import Raw  #22 (line in Coconut source)
from prelude.Data.Avro.Internal.Logical import to_bytes  #22 (line in Coconut source)
from prelude.Data.Avro.Internal.Logical import to_raw  #22 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import fields_of  #23 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import has_fields  #23 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import is_enum  #23 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import name_of  #23 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import owner_of  #23 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import symbols_of  #23 (line in Coconut source)
from prelude.Data.Avro.Internal.Names import variants_of  #23 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Array  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Boolean  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Bytes  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DArray  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DEnum  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DMap  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DNull  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DRecord  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import DUnion  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Double  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Enum  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Fixed  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Float  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Int  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Long  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Map  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import NamedType  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Null  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Record  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Resolve  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Schema  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import SchemaError  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import String  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Union  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import extractBindings  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import logicalTypeOf  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import resolved  #26 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import typeName  #26 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #56 (line in Coconut source)


class ToAvro(T.Protocol):  #59 (line in Coconut source)
    """
    class ToAvro a where toAvro :: Schema -> a -> Builder
    -- overridden by __toAvro__
    """  #63 (line in Coconut source)
    def __toAvro__(self, schema: Schema, /) -> T.Any:  #64 (line in Coconut source)
        ...  #64 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #64 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #64 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def toAvro(schema: Schema, x: T.Any) -> bytes:  #67 (line in Coconut source)
    """
    toAvro :: ToAvro a => Schema -> a -> Builder
    -- raises a SchemaError if it's not what the schema says
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(writer(schema))(x)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toAvro)  #67 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def writer(schema: Schema) -> _coconut.typing.Callable[[T.Any], bytes]:  #75 (line in Coconut source)
    """Writes any number of values with the same schema."""  #76 (line in Coconut source)
    return _coconut_tail_call_of(_writer_of)(_resolver(schema), schema)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writer)  #75 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def _resolver(schema: Schema) -> Resolve:  #80 (line in Coconut source)
    return _coconut_tail_call_of(memoize(None))(_coconut_partial(  #80 (line in Coconut source)
        resolved, extractBindings(schema)))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolver)  #80 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def record(schema: Schema, fields: _coconut.typing.Union[T.Mapping[str, T.Any], _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Any])]]) -> bytes:  #85 (line in Coconut source)
    """
    record :: Schema -> [(Text, Encoder)] -> Builder
    -- a record from its fields' names and values
    """  #89 (line in Coconut source)
    return _coconut_tail_call_of(toAvro)(schema, dict(fields))  #90 (line in Coconut source)


# Numbers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #85 (line in Coconut source)


if TYPE_CHECKING:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    def put_long(n: int) -> bytes:  #96 (line in Coconut source)
        """A number in groups of seven bits, whose lowest one is the sign."""  #96 (line in Coconut source)

        if -64 <= n < 64:  #99 (line in Coconut source)
            return bytes((n * 2 if n >= 0 else -2 * n - 1,))  #99 (line in Coconut source)
        return _groups(b"", n * 2 if n >= 0 else -2 * n - 1)  #100 (line in Coconut source)


else:  #96 (line in Coconut source)
    @_coconut_tco  #96 (line in Coconut source)
    @_coconut_match_params('0 n', {"n": 'int', "return": 'bytes'})  #96 (line in Coconut source)
    def put_long(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #96 (line in Coconut source)
        """A number in groups of seven bits, whose lowest one is the sign."""  #96 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #96 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #96 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #96 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #96 (line in Coconut source)
        if not _coconut_match_check_0:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #99 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_0  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                n = _coconut_match_set_name_n  #99 (line in Coconut source)
                if -64 <= n < 64:  #99 (line in Coconut source)

                    return bytes((n * 2 if n >= 0 else -2 * n - 1,))  #99 (line in Coconut source)
                else:  #99 (line in Coconut source)
                    _coconut_match_check_0 = False  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #100 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_1  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                n = _coconut_match_set_name_n  #100 (line in Coconut source)

                return _coconut_tail_call_of(_groups)(b"", n * 2 if n >= 0 else -2 * n - 1)  #100 (line in Coconut source)



        if _coconut_match_check_0 is False:  #96 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def put_long', _coconut_match_args, _coconut_match_kwargs)  #96 (line in Coconut source)




@_coconut_tco  #103 (line in Coconut source)
def _groups(before: bytes, n: int) -> bytes:  #103 (line in Coconut source)
    while True:  #103 (line in Coconut source)
        if n < 128:  #104 (line in Coconut source)
            return before + bytes((n,))  #104 (line in Coconut source)
        try:  #105 (line in Coconut source)
            _coconut_tre_check_0 = _groups is _coconut_recursive_func_0  #105 (line in Coconut source)
        except _coconut.NameError:  #105 (line in Coconut source)
            _coconut_tre_check_0 = False  #105 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #105 (line in Coconut source)
            (before, n,) = (before + bytes((n & 127 | 128,)), n >> 7,)  #105 (line in Coconut source)
            continue  #105 (line in Coconut source)
        else:  #105 (line in Coconut source)
            return _coconut_tail_call_of(_groups)(before + bytes((n & 127 | 128,)), n >> 7)  #105 (line in Coconut source)
        return None  #103 (line in Coconut source)


_coconut_recursive_func_0 = _groups  #103 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_groups)  #103 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def _whole_number(schema: Schema, bits: int, x: T.Any) -> bytes:  #109 (line in Coconut source)
    if not (_coconut.isinstance)(x, int) or (_coconut.isinstance)(x, bool):  #110 (line in Coconut source)
        _cannot(schema, x)  #111 (line in Coconut source)
    if not -2**(bits - 1) <= x < 2**(bits - 1):  #112 (line in Coconut source)
        raise SchemaError(f"{x} doesn't fit into the type {typeName(schema)}")  #113 (line in Coconut source)
    return _coconut_tail_call_of(put_long)(x)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole_number)  #109 (line in Coconut source)


def _real_number(schema: Schema, x: T.Any) -> bytes:  #117 (line in Coconut source)
    try:  #118 (line in Coconut source)
        return _pack("<f" if (isinstance)(schema, Float) else "<d", x)  #119 (line in Coconut source)
    except (_struct_error, OverflowError):  #120 (line in Coconut source)
        _cannot(schema, x)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_real_number)  #117 (line in Coconut source)


def _cannot(schema: Schema, x: T.Any) -> T.NoReturn:  #124 (line in Coconut source)
    raise SchemaError(f"can't write {x!r} as {typeName(schema)}")  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cannot)  #124 (line in Coconut source)


def _with_length(bs: bytes) -> bytes:  #128 (line in Coconut source)
    return put_long(len(bs)) + bs  #128 (line in Coconut source)


# Everything:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_length)  #128 (line in Coconut source)


def _writer_of(env: Resolve, schema: Schema) -> _coconut.typing.Callable[[T.Any], bytes]:  #134 (line in Coconut source)
    """How to write things with a schema."""  #135 (line in Coconut source)
    write = _plain_writer(env, schema)  #136 (line in Coconut source)
    return lambda x: write(_simplified(schema, x))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_writer_of)  #134 (line in Coconut source)


if TYPE_CHECKING:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def _simplified(schema: Schema, x: T.Any) -> T.Any:  #140 (line in Coconut source)
        """What stands for something, if that's something else."""  #140 (line in Coconut source)

        _coconut_case_x_0 = x  #143 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toAvro__"):  #143 (line in Coconut source)
            return _simplified(schema, method(_coconut_case_x_0, "__toAvro__")(schema))  #144 (line in Coconut source)
        _coconut_case_item_0 = x  #145 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #145 (line in Coconut source)
        if _coconut.bool():  #145 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #145 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #145 (line in Coconut source)
            if not (isinstance)(_coconut_case_x_1, Identity):  #145 (line in Coconut source)
                return _simplified(schema, _coconut_case_x_1.unwrap())  #146 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #147 (line in Coconut source)
        return _coconut_case_x_2  #147 (line in Coconut source)


else:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    @_coconut_match_params('0 schema, x', {"schema": 'Schema', "x": 'T.Any', "return": 'T.Any'})  #140 (line in Coconut source)
    def _simplified(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #140 (line in Coconut source)
        """What stands for something, if that's something else."""  #140 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #140 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #140 (line in Coconut source)
        while True:  #140 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #140 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #140 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #140 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #140 (line in Coconut source)
            if not _coconut_match_check_1:  #143 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("schema" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("schema")  #143 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #143 (line in Coconut source)
                    _coconut_match_set_name_schema = _coconut_match_temp_2  #143 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_3  #143 (line in Coconut source)
                    if not _coconut_match_kwargs:  #143 (line in Coconut source)
                        _coconut_match_check_1 = True  #143 (line in Coconut source)
                if _coconut_match_check_1:  #143 (line in Coconut source)
                    schema = _coconut_match_set_name_schema  #143 (line in Coconut source)
                    x = _coconut_match_set_name_x  #143 (line in Coconut source)
                    if (defines)(x, "__toAvro__"):  #143 (line in Coconut source)

                        try:  #144 (line in Coconut source)
                            _coconut_tre_check_0 = _simplified is _coconut_recursive_func_1  #144 (line in Coconut source)
                        except _coconut.NameError:  #144 (line in Coconut source)
                            _coconut_tre_check_0 = False  #144 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #144 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(schema, method(x, "__toAvro__")(schema))  #144 (line in Coconut source)
                            continue  #144 (line in Coconut source)
                        else:  #144 (line in Coconut source)
                            return _coconut_tail_call_of(_simplified)(schema, method(x, "__toAvro__")(schema))  #144 (line in Coconut source)

                    else:  #143 (line in Coconut source)
                        _coconut_match_check_1 = False  #143 (line in Coconut source)

            if not _coconut_match_check_1:  #145 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("schema" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("schema")  #145 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #145 (line in Coconut source)
                    _coconut_match_set_name_schema = _coconut_match_temp_4  #145 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_5, Wrapper):  #145 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_1 = True  #145 (line in Coconut source)
                if _coconut_match_check_1:  #145 (line in Coconut source)
                    schema = _coconut_match_set_name_schema  #145 (line in Coconut source)
                    x = _coconut_match_set_name_x  #145 (line in Coconut source)
                    if not (isinstance)(x, Identity):  #145 (line in Coconut source)

                        try:  #146 (line in Coconut source)
                            _coconut_tre_check_0 = _simplified is _coconut_recursive_func_1  #146 (line in Coconut source)
                        except _coconut.NameError:  #146 (line in Coconut source)
                            _coconut_tre_check_0 = False  #146 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #146 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(schema, x.unwrap())  #146 (line in Coconut source)
                            continue  #146 (line in Coconut source)
                        else:  #146 (line in Coconut source)
                            return _coconut_tail_call_of(_simplified)(schema, x.unwrap())  #146 (line in Coconut source)

                    else:  #145 (line in Coconut source)
                        _coconut_match_check_1 = False  #145 (line in Coconut source)

            if not _coconut_match_check_1:  #147 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #147 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #147 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_6  #147 (line in Coconut source)
                    if not _coconut_match_kwargs:  #147 (line in Coconut source)
                        _coconut_match_check_1 = True  #147 (line in Coconut source)
                if _coconut_match_check_1:  #147 (line in Coconut source)
                    x = _coconut_match_set_name_x  #147 (line in Coconut source)

                    return x  #147 (line in Coconut source)



            if _coconut_match_check_1 is False:  #140 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _simplified', _coconut_match_args, _coconut_match_kwargs)  #140 (line in Coconut source)
            return None  #140 (line in Coconut source)

    _coconut_recursive_func_1 = _simplified  #140 (line in Coconut source)



def _plain_writer(env: Resolve, schema: Schema) -> _coconut.typing.Callable[[T.Any], bytes]:  #150 (line in Coconut source)
    _coconut_case_match_to_0 = schema  #151 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #152 (line in Coconut source)
    if TYPE_CHECKING:  #152 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #152 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Null if TYPE_CHECKING or _coconut_type(Null) is _coconut_type else _coconut_checkable(Null)):  #152 (line in Coconut source)
        _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Null, 'Null', 0)  # type: _coconut_matched_fields  #152 (line in Coconut source)
        if _coconut_match_temp_7 is not None:  #152 (line in Coconut source)
            _coconut_case_match_check_0 = True  #152 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #152 (line in Coconut source)
        if TYPE_CHECKING:  #152 (line in Coconut source)
            assert _coconut.isinstance(schema, Null)  #152 (line in Coconut source)
        return lambda x: b"" if _is_null(x) else _cannot(schema, x)  #153 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #154 (line in Coconut source)
        if TYPE_CHECKING:  #154 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #154 (line in Coconut source)
            assert not _coconut.isinstance(schema, _coconut.unhandled_data_type(Null, 0)[0] or Null)  #154 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Boolean if TYPE_CHECKING or _coconut_type(Boolean) is _coconut_type else _coconut_checkable(Boolean)):  #154 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_0, Boolean, 'Boolean', 0)  # type: _coconut_matched_fields  #154 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #154 (line in Coconut source)
                _coconut_case_match_check_0 = True  #154 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                assert _coconut.isinstance(schema, Boolean)  #154 (line in Coconut source)
            return lambda x: bytes((x,)) if (_coconut.isinstance)(x, bool) else _cannot(schema, x)  #155 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #156 (line in Coconut source)
            assert not _coconut.isinstance(schema, _coconut.unhandled_data_type(Boolean, 0)[0] or Boolean)  #156 (line in Coconut source)
            _coconut_match_set_name_logical = _coconut_sentinel  #156 (line in Coconut source)
            logical = _coconut_sentinel  #156 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Int if TYPE_CHECKING or _coconut_type(Int) is _coconut_type else _coconut_checkable(Int)):  #156 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_0, Int, 'Int', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #156 (line in Coconut source)
                _coconut_match_set_name_logical = _coconut_match_temp_9[0]  #156 (line in Coconut source)
                _coconut_case_match_check_0 = True  #156 (line in Coconut source)
        if _coconut_case_match_check_0:  #156 (line in Coconut source)
            logical = _coconut_match_set_name_logical  #156 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                assert _coconut.isinstance(schema, Int)  #156 (line in Coconut source)
            return _coconut_base_compose(_coconut_partial(to_raw, logical), (_coconut_partial(_whole_number, schema, 32), 0, False))  #157 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #158 (line in Coconut source)
        if TYPE_CHECKING:  #158 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #158 (line in Coconut source)
            assert not _coconut.isinstance(schema, _coconut.unhandled_data_type(Int, 1)[0] or Int)  #158 (line in Coconut source)
            _coconut_match_set_name_logical = _coconut_sentinel  #158 (line in Coconut source)
            logical = _coconut_sentinel  #158 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Long if TYPE_CHECKING or _coconut_type(Long) is _coconut_type else _coconut_checkable(Long)):  #158 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, Long, 'Long', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #158 (line in Coconut source)
                _coconut_match_set_name_logical = _coconut_match_temp_10[0]  #158 (line in Coconut source)
                _coconut_case_match_check_0 = True  #158 (line in Coconut source)
        if _coconut_case_match_check_0:  #158 (line in Coconut source)
            logical = _coconut_match_set_name_logical  #158 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                assert _coconut.isinstance(schema, Long)  #158 (line in Coconut source)
            return _coconut_base_compose(_coconut_partial(to_raw, logical), (_coconut_partial(_whole_number, schema, 64), 0, False))  #159 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
        if TYPE_CHECKING:  #160 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
            assert not _coconut.isinstance(schema, _coconut.unhandled_data_type(Long, 1)[0] or Long)  #160 (line in Coconut source)
        _coconut_case_match_check_0 = True  #160 (line in Coconut source)
        if _coconut_case_match_check_0:  #160 (line in Coconut source)
            _coconut_case_match_check_0 = False  #160 (line in Coconut source)
            if not _coconut_case_match_check_0:  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Float if TYPE_CHECKING or _coconut_type(Float) is _coconut_type else _coconut_checkable(Float)):  #160 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, Float, 'Float', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #160 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #160 (line in Coconut source)

            if not _coconut_case_match_check_0:  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Double if TYPE_CHECKING or _coconut_type(Double) is _coconut_type else _coconut_checkable(Double)):  #160 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_0, Double, 'Double', 0)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #160 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #160 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                assert _coconut.isinstance(schema, (Float, Double))  #160 (line in Coconut source)
            return _coconut_partial(_real_number, schema)  #161 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #162 (line in Coconut source)
        if TYPE_CHECKING:  #162 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #162 (line in Coconut source)
            assert not _coconut.isinstance(schema, (_coconut.unhandled_data_type(Float, 0)[0] or Float, _coconut.unhandled_data_type(Double, 0)[0] or Double))  #162 (line in Coconut source)
        _coconut_case_match_check_0 = True  #162 (line in Coconut source)
        if _coconut_case_match_check_0:  #162 (line in Coconut source)
            _coconut_case_match_check_0 = False  #162 (line in Coconut source)
            if not _coconut_case_match_check_0:  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #162 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_0, String, 'String', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #162 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #162 (line in Coconut source)

            if not _coconut_case_match_check_0:  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Bytes if TYPE_CHECKING or _coconut_type(Bytes) is _coconut_type else _coconut_checkable(Bytes)):  #162 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Bytes, 'Bytes', 1)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #162 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #162 (line in Coconut source)

        if _coconut_case_match_check_0 is True:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                assert _coconut.isinstance(schema, (String, Bytes))  #162 (line in Coconut source)
            return _coconut_base_compose(_coconut_partial(_bytes_of, schema, None), (_with_length, 0, False))  #163 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #164 (line in Coconut source)
        if TYPE_CHECKING:  #164 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #164 (line in Coconut source)
            assert not _coconut.isinstance(schema, (_coconut.unhandled_data_type(String, 1)[0] or String, _coconut.unhandled_data_type(Bytes, 1)[0] or Bytes))  #164 (line in Coconut source)
            _coconut_match_set_name_size = _coconut_sentinel  #164 (line in Coconut source)
            size = _coconut_sentinel  #164 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Fixed if TYPE_CHECKING or _coconut_type(Fixed) is _coconut_type else _coconut_checkable(Fixed)):  #164 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_0, Fixed, 'Fixed', 4)  # type: _coconut_matched_fields  #164 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #164 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_15[1]  #164 (line in Coconut source)
                _coconut_case_match_check_0 = True  #164 (line in Coconut source)
        if _coconut_case_match_check_0:  #164 (line in Coconut source)
            size = _coconut_match_set_name_size  #164 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                assert _coconut.isinstance(schema, Fixed)  #164 (line in Coconut source)
            return _coconut_partial(_bytes_of, schema, size)  #165 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #166 (line in Coconut source)
        if TYPE_CHECKING:  #166 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #166 (line in Coconut source)
            assert not _coconut.isinstance(schema, _coconut.unhandled_data_type(Fixed, 4)[0] or Fixed)  #166 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Enum if TYPE_CHECKING or _coconut_type(Enum) is _coconut_type else _coconut_checkable(Enum)):  #166 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_0, Enum, 'Enum', 5)  # type: _coconut_matched_fields  #166 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #166 (line in Coconut source)
                _coconut_case_match_check_0 = True  #166 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                assert _coconut.isinstance(schema, Enum)  #166 (line in Coconut source)
            return lambda x: put_long(_symbol_index(schema, x))  #167 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #168 (line in Coconut source)
        if TYPE_CHECKING:  #168 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #168 (line in Coconut source)
            assert not _coconut.isinstance(schema, _coconut.unhandled_data_type(Enum, 5)[0] or Enum)  #168 (line in Coconut source)
            _coconut_match_set_name_item = _coconut_sentinel  #168 (line in Coconut source)
            item = _coconut_sentinel  #168 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #168 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_0, Array, 'Array', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #168 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_temp_17[0]  #168 (line in Coconut source)
                _coconut_case_match_check_0 = True  #168 (line in Coconut source)
        if _coconut_case_match_check_0:  #168 (line in Coconut source)
            item = _coconut_match_set_name_item  #168 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                assert _coconut.isinstance(schema, Array)  #168 (line in Coconut source)
            return _coconut_partial(_array, schema, _writer_of(env, item))  #169 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #170 (line in Coconut source)
        if TYPE_CHECKING:  #170 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #170 (line in Coconut source)
            assert not _coconut.isinstance(schema, _coconut.unhandled_data_type(Array, 1)[0] or Array)  #170 (line in Coconut source)
            _coconut_match_set_name_values = _coconut_sentinel  #170 (line in Coconut source)
            values = _coconut_sentinel  #170 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Map if TYPE_CHECKING or _coconut_type(Map) is _coconut_type else _coconut_checkable(Map)):  #170 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_0, Map, 'Map', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #170 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_match_temp_18[0]  #170 (line in Coconut source)
                _coconut_case_match_check_0 = True  #170 (line in Coconut source)
        if _coconut_case_match_check_0:  #170 (line in Coconut source)
            values = _coconut_match_set_name_values  #170 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                assert _coconut.isinstance(schema, Map)  #170 (line in Coconut source)
            return _coconut_partial(_map, schema, _writer_of(env, values))  #171 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #172 (line in Coconut source)
        if TYPE_CHECKING:  #172 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #172 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #172 (line in Coconut source)
            name = _coconut_sentinel  #172 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, NamedType if TYPE_CHECKING or _coconut_type(NamedType) is _coconut_type else _coconut_checkable(NamedType)):  #172 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_0, NamedType, 'NamedType', 1)  # type: _coconut_matched_fields  #172 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #172 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_19[0]  #172 (line in Coconut source)
                _coconut_case_match_check_0 = True  #172 (line in Coconut source)
        if _coconut_case_match_check_0:  #172 (line in Coconut source)
            name = _coconut_match_set_name_name  #172 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #172 (line in Coconut source)
            # (not until it's needed, since it can be inside of itself)
            return lambda x: _named_writer(env, name)(x)  #174 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #175 (line in Coconut source)
        if TYPE_CHECKING:  #175 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #175 (line in Coconut source)
            _coconut_match_set_name_options = _coconut_sentinel  #175 (line in Coconut source)
            options = _coconut_sentinel  #175 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Union if TYPE_CHECKING or _coconut_type(Union) is _coconut_type else _coconut_checkable(Union)):  #175 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_0, Union, 'Union', 1)  # type: _coconut_matched_fields  #175 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #175 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_20[0]  #175 (line in Coconut source)
                _coconut_case_match_check_0 = True  #175 (line in Coconut source)
        if _coconut_case_match_check_0:  #175 (line in Coconut source)
            options = _coconut_match_set_name_options  #175 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #175 (line in Coconut source)
            return _coconut_partial(_option,  #176 (line in Coconut source)
                env, options, [_writer_of(env, option) for option in options])  #177 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #179 (line in Coconut source)
        if TYPE_CHECKING:  #179 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #179 (line in Coconut source)
            assert not _coconut.isinstance(schema, (_coconut.unhandled_data_type(Map, 1)[0] or Map, _coconut.unhandled_data_type(NamedType, 1)[0] or NamedType, _coconut.unhandled_data_type(Union, 1)[0] or Union))  #179 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #179 (line in Coconut source)
            fields = _coconut_sentinel  #179 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Record if TYPE_CHECKING or _coconut_type(Record) is _coconut_type else _coconut_checkable(Record)):  #179 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_0, Record, 'Record', 4)  # type: _coconut_matched_fields  #179 (line in Coconut source)
            if _coconut_match_temp_21 is not None:  #179 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_21[1]  #179 (line in Coconut source)
                _coconut_case_match_check_0 = True  #179 (line in Coconut source)
        if _coconut_case_match_check_0:  #179 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #179 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #179 (line in Coconut source)
            if TYPE_CHECKING:  #179 (line in Coconut source)
                assert _coconut.isinstance(schema, Record)  #179 (line in Coconut source)
            return _coconut_partial(_record,  #180 (line in Coconut source)
                schema,  #181 (line in Coconut source)
                [(field, _writer_of(env, field.fldType)) for field in fields])  #182 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
        if TYPE_CHECKING:  #151 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #151 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Null, 0)[0] or Null) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Boolean, 0)[0] or Boolean) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Int, 1)[0] or Int) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Long, 1)[0] or Long) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Float, 0)[0] or Float) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Double, 0)[0] or Double) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(String, 1)[0] or String) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Bytes, 1)[0] or Bytes) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Fixed, 4)[0] or Fixed) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Enum, 5)[0] or Enum) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Array, 1)[0] or Array) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Map, 1)[0] or Map) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(NamedType, 1)[0] or NamedType) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Union, 1)[0] or Union) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Record, 4)[0] or Record):  #151 (line in Coconut source)
                _coconut.match_already_handled()  #151 (line in Coconut source)
            else:  #151 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #151 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #151 (line in Coconut source)
            assert not _coconut.isinstance(schema, _coconut.unhandled_data_type(Record, 4)[0] or Record)  #151 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain_writer)  #150 (line in Coconut source)


@memoize(1024)  #186 (line in Coconut source)
@_coconut_tco  #187 (line in Coconut source)
@_coconut_lazy_annotated  #187 (line in Coconut source)
def _named_writer(env: Resolve, name: T.Any) -> _coconut.typing.Callable[[T.Any], bytes]:  #187 (line in Coconut source)
    return _coconut_tail_call_of(_writer_of)(  #187 (line in Coconut source)
        env, env(name))  #188 (line in Coconut source)



def _is_null(x: T.Any) -> bool:  #192 (line in Coconut source)
    return x is None or (isinstance)(x, Nothing) or type(x) is tuple and not x  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_null)  #192 (line in Coconut source)


def _bytes_of(schema: T.Any, size: _coconut.typing.Optional[int], x: T.Any) -> bytes:  #196 (line in Coconut source)
    raw = to_raw(logicalTypeOf(schema), x)  #197 (line in Coconut source)
    bs = (  #198 (line in Coconut source)
        raw if (_coconut.isinstance)(raw, bytes)  #199 (line in Coconut source)
        else bytes(raw) if (_coconut.isinstance)(raw, (bytearray, memoryview))  #200 (line in Coconut source)
        else raw.encode("utf-8") if (_coconut.isinstance)(raw, str)  #201 (line in Coconut source)
        else to_bytes(raw, size) if (_coconut.isinstance)(raw, int) and not (_coconut.isinstance)(raw, bool) and (  #202 (line in Coconut source)
            logicalTypeOf(schema) is not None)  #203 (line in Coconut source)
        else _cannot(schema, x))  #205 (line in Coconut source)
    if size is not None and len(bs) != size:  #207 (line in Coconut source)
        raise SchemaError(f"{typeName(schema)} has {size} bytes, not {len(bs)}")  #208 (line in Coconut source)
    return bs  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bytes_of)  #196 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def _symbol_index(schema: T.Any, x: T.Any) -> int:  #212 (line in Coconut source)
    _coconut_where_symbol_0 = symbol_of(x)  #217 (line in Coconut source)


    if _coconut_where_symbol_0 in schema.symbols:  #214 (line in Coconut source)
        return _coconut_tail_call_of([*schema.symbols,].index)(_coconut_where_symbol_0)  #213 (line in Coconut source)
    return _coconut_tail_call_of(_cannot)(schema, x)  #215 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_symbol_index)  #212 (line in Coconut source)


def symbol_of(x: T.Any) -> _coconut.typing.Optional[str]:  #220 (line in Coconut source)
    """What a value of an enum is called."""  #221 (line in Coconut source)
    return (  #222 (line in Coconut source)
        x if (_coconut.isinstance)(x, str)  #223 (line in Coconut source)
        else symbols_of(type(x))[variants_of(type(x)).index(type(x))] if is_enum(type(x))  #224 (line in Coconut source)
        else None)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symbol_of)  #220 (line in Coconut source)


def _is_listed(x: T.Any) -> bool:  #229 (line in Coconut source)
    """Whether it's an Avro array."""  #230 (line in Coconut source)
    return (  #231 (line in Coconut source)
        (isinstance)(x, _abc.Iterable) and  #232 (line in Coconut source)
        not (isinstance)(x, (str, bytes, _abc.Mapping, Just, Nothing, Left, Right))  #233 (line in Coconut source)
        and not has_fields(type(x)))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_listed)  #229 (line in Coconut source)


def _array(schema: Schema, write: _coconut.typing.Callable[[T.Any], bytes], xs: T.Any) -> bytes:  #238 (line in Coconut source)
    if not _is_listed(xs):  #239 (line in Coconut source)
        _cannot(schema, xs)  #240 (line in Coconut source)
    written = [write(x) for x in toList(xs)]  #241 (line in Coconut source)
    return put_long(len(written)) + b"".join(written) + b"\0" if written else b"\0"  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_array)  #238 (line in Coconut source)


def _map(schema: Schema, write: _coconut.typing.Callable[[T.Any], bytes], xs: T.Any) -> bytes:  #245 (line in Coconut source)
    if not (isinstance)(xs, _abc.Mapping):  #246 (line in Coconut source)
        _cannot(schema, xs)  #247 (line in Coconut source)
    return (  #248 (line in Coconut source)
        put_long(len(xs)) + b"".join([  #249 (line in Coconut source)
            _with_length(str(key).encode("utf-8")) + write(x) for key, x in xs.items()  #250 (line in Coconut source)
        ]) + b"\0"  #251 (line in Coconut source)
        if xs else b"\0")  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map)  #245 (line in Coconut source)


def _record(schema: T.Any, fields: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut.typing.Callable[[T.Any], bytes]])], x: T.Any) -> bytes:  #256 (line in Coconut source)
    values = values_of(schema, x)  #257 (line in Coconut source)

    @_coconut_tco  #259 (line in Coconut source)
    def of_field(field: T.Any, write: _coconut.typing.Callable[[T.Any], bytes]) -> bytes:  #259 (line in Coconut source)
        if field.fldName in values:  #260 (line in Coconut source)
            return _coconut_tail_call_of(write)(values[field.fldName])  #261 (line in Coconut source)
        if field.fldDefault is None:  #262 (line in Coconut source)
            raise SchemaError(  #263 (line in Coconut source)
                f"{x!r} has no field {field.fldName!r}, which {schema.name} needs")  #264 (line in Coconut source)
        return _coconut_tail_call_of(write)(_default_value(field.fldDefault))  #266 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(of_field, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "bytes": lambda: bytes})  #259 (line in Coconut source)


    return b"".join([of_field(field, write) for field, write in fields])  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_record)  #256 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def _default_value(default: T.Any) -> T.Any:  #271 (line in Coconut source)
    """Something that's written as a default is."""  #272 (line in Coconut source)
    _coconut_case_match_to_1 = default  #273 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #274 (line in Coconut source)
    if TYPE_CHECKING:  #274 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #274 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, DNull if TYPE_CHECKING or _coconut_type(DNull) is _coconut_type else _coconut_checkable(DNull)):  #274 (line in Coconut source)
        _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_1, DNull, 'DNull', 0)  # type: _coconut_matched_fields  #274 (line in Coconut source)
        if _coconut_match_temp_22 is not None:  #274 (line in Coconut source)
            _coconut_case_match_check_1 = True  #274 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #274 (line in Coconut source)
        return None  #274 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #275 (line in Coconut source)
        if TYPE_CHECKING:  #275 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #275 (line in Coconut source)
            _coconut_match_set_name_values = _coconut_sentinel  #275 (line in Coconut source)
            values = _coconut_sentinel  #275 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, DArray if TYPE_CHECKING or _coconut_type(DArray) is _coconut_type else _coconut_checkable(DArray)):  #275 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_1, DArray, 'DArray', 1)  # type: _coconut_matched_fields  #275 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #275 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_match_temp_23[0]  #275 (line in Coconut source)
                _coconut_case_match_check_1 = True  #275 (line in Coconut source)
        if _coconut_case_match_check_1:  #275 (line in Coconut source)
            values = _coconut_match_set_name_values  #275 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #275 (line in Coconut source)
            return [_default_value(x) for x in values]  #275 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #276 (line in Coconut source)
        if TYPE_CHECKING:  #276 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #276 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #276 (line in Coconut source)
            items = _coconut_sentinel  #276 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, DMap if TYPE_CHECKING or _coconut_type(DMap) is _coconut_type else _coconut_checkable(DMap)):  #276 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_1, DMap, 'DMap', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #276 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_24[0]  #276 (line in Coconut source)
                _coconut_case_match_check_1 = True  #276 (line in Coconut source)
        if _coconut_case_match_check_1:  #276 (line in Coconut source)
            items = _coconut_match_set_name_items  #276 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #276 (line in Coconut source)
            return {key: _default_value(x) for key, x in items.items()}  #276 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #277 (line in Coconut source)
        if TYPE_CHECKING:  #277 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #277 (line in Coconut source)
            _coconut_match_set_name_items = _coconut_sentinel  #277 (line in Coconut source)
            items = _coconut_sentinel  #277 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, DRecord if TYPE_CHECKING or _coconut_type(DRecord) is _coconut_type else _coconut_checkable(DRecord)):  #277 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_1, DRecord, 'DRecord', 2)  # type: _coconut_matched_fields  #277 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #277 (line in Coconut source)
                _coconut_match_set_name_items = _coconut_match_temp_25[1]  #277 (line in Coconut source)
                _coconut_case_match_check_1 = True  #277 (line in Coconut source)
        if _coconut_case_match_check_1:  #277 (line in Coconut source)
            items = _coconut_match_set_name_items  #277 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #277 (line in Coconut source)
            return {key: _default_value(x) for key, x in items.items()}  #277 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #278 (line in Coconut source)
        if TYPE_CHECKING:  #278 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #278 (line in Coconut source)
            _coconut_match_set_name_options = _coconut_sentinel  #278 (line in Coconut source)
            _coconut_match_set_name_schema = _coconut_sentinel  #278 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #278 (line in Coconut source)
            options = _coconut_sentinel  #278 (line in Coconut source)
            schema = _coconut_sentinel  #278 (line in Coconut source)
            x = _coconut_sentinel  #278 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, DUnion if TYPE_CHECKING or _coconut_type(DUnion) is _coconut_type else _coconut_checkable(DUnion)):  #278 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_1, DUnion, 'DUnion', 3)  # type: _coconut_matched_fields  #278 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #278 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_26[0]  #278 (line in Coconut source)
                _coconut_match_set_name_schema = _coconut_match_temp_26[1]  #278 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_26[2]  #278 (line in Coconut source)
                _coconut_case_match_check_1 = True  #278 (line in Coconut source)
        if _coconut_case_match_check_1:  #278 (line in Coconut source)
            options = _coconut_match_set_name_options  #278 (line in Coconut source)
            schema = _coconut_match_set_name_schema  #278 (line in Coconut source)
            x = _coconut_match_set_name_x  #278 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #278 (line in Coconut source)
            return InOption(  #278 (line in Coconut source)
                [*options,].index(schema), _default_value(x))  #279 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #281 (line in Coconut source)
        if TYPE_CHECKING:  #281 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #281 (line in Coconut source)
            _coconut_match_set_name_symbol = _coconut_sentinel  #281 (line in Coconut source)
            symbol = _coconut_sentinel  #281 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, DEnum if TYPE_CHECKING or _coconut_type(DEnum) is _coconut_type else _coconut_checkable(DEnum)):  #281 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_1, DEnum, 'DEnum', 3)  # type: _coconut_matched_fields  #281 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #281 (line in Coconut source)
                _coconut_match_set_name_symbol = _coconut_match_temp_27[2]  #281 (line in Coconut source)
                _coconut_case_match_check_1 = True  #281 (line in Coconut source)
        if _coconut_case_match_check_1:  #281 (line in Coconut source)
            symbol = _coconut_match_set_name_symbol  #281 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #281 (line in Coconut source)
            return symbol  #281 (line in Coconut source)
    if TYPE_CHECKING:  #282 (line in Coconut source)
        assert not _coconut.isinstance(default, (_coconut.unhandled_data_type(DNull, 0)[0] or DNull, _coconut.unhandled_data_type(DArray, 1)[0] or DArray, _coconut.unhandled_data_type(DMap, 1)[0] or DMap, _coconut.unhandled_data_type(DRecord, 2)[0] or DRecord, _coconut.unhandled_data_type(DUnion, 3)[0] or DUnion, _coconut.unhandled_data_type(DEnum, 3)[0] or DEnum))  #282 (line in Coconut source)
    if (_coconut.isinstance)(default.value, int) and not (_coconut.isinstance)(default.value,  #283 (line in Coconut source)
        bool):  #284 (line in Coconut source)
        return _coconut_tail_call_of(Raw)(default.value)  #283 (line in Coconut source)
    return default.value  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default_value)  #271 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def values_of(schema: Schema, x: T.Any) -> T.Mapping[str, T.Any]:  #288 (line in Coconut source)
    """A record's fields, by their names in the schema."""  #289 (line in Coconut source)
    if (isinstance)(x, _abc.Mapping):  #291 (line in Coconut source)
        return x  #291 (line in Coconut source)
    if has_fields(type(x)):  #293 (line in Coconut source)
        return {field.name: getattr(x, field.attribute) for field in fields_of(type(x))}  #292 (line in Coconut source)
    return _coconut_tail_call_of(_cannot)(schema, x)  #294 (line in Coconut source)


# Unions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(values_of)  #288 (line in Coconut source)


class InOption(_coconut.NamedTuple("InOption", [("index", 'int'), ("value", 'T.Any')])):  #301 (line in Coconut source)
    """
    data EitherN
    -- a value, and which option of a union it's for, by its position. That's only
    --  needed if more than one of them could have it, such as int and long
    """  #306 (line in Coconut source)


    __slots__ = ()  #301 (line in Coconut source)
    _coconut_is_data = True  #301 (line in Coconut source)
    __match_args__ = ('index', 'value')  #301 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #301 (line in Coconut source)
    def __eq__(self, other):  #301 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #301 (line in Coconut source)
    def __hash__(self):  #301 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #301 (line in Coconut source)
    if not TYPE_CHECKING:  #301 (line in Coconut source)
        index: int  #301 (line in Coconut source)
        value: T.Any  #301 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #301 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #301 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #301 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #301 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #301 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (index, value,) = _coconut.data_field_getters(2)  #301 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #301 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('index', 'value'))  #301 (line in Coconut source)

def _option(  #309 (line in Coconut source)
    env: Resolve,  #310 (line in Coconut source)
    options: _coconut.typing.Sequence[Schema],  #311 (line in Coconut source)
    writers: _coconut.typing.Sequence[(_coconut.typing.Callable[[T.Any], bytes])],  #312 (line in Coconut source)
    x: T.Any  #313 (line in Coconut source)
    ) -> bytes:  #314 (line in Coconut source)
    _coconut_where_i_0, _coconut_where_value_0 = option_for(env, options, x)  #316 (line in Coconut source)


    return put_long(_coconut_where_i_0) + writers[_coconut_where_i_0](_coconut_where_value_0)  #315 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option)  #309 (line in Coconut source)


if TYPE_CHECKING:  #319 (line in Coconut source)
    def option_for(env: Resolve, options: _coconut.typing.Sequence[Schema], x: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #319 (line in Coconut source)
        """Which of a union's options something is, and what to write for that one."""  #319 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #324 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #326 (line in Coconut source)
        if _coconut.isinstance(x, InOption):  #322 (line in Coconut source)
            _coconut_case_i_0 = x.index  #322 (line in Coconut source)
            _coconut_case_x_3 = x.value  #322 (line in Coconut source)
            return (_coconut_case_i_0, _coconut_case_x_3)  #322 (line in Coconut source)
        _coconut_case_item_1 = x  #323 (line in Coconut source)
        if _coconut.bool():  #323 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Left)  #323 (line in Coconut source)
            _coconut_case_x_4 = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_1))[0]  #323 (line in Coconut source)
            if len(options) == 2:  #323 (line in Coconut source)
                return (0, _coconut_case_x_4)  #323 (line in Coconut source)
        _coconut_case_item_2 = x  #324 (line in Coconut source)
        if _coconut.bool():  #324 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Right)  #324 (line in Coconut source)
            _coconut_case_x_5 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_item_2))[0]  #324 (line in Coconut source)
            if len(options) == 2:  #324 (line in Coconut source)
                return (1, _coconut_case_x_5)  #324 (line in Coconut source)
        _coconut_case_item_3 = x  #325 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Identity, _coconut.typing.cast(Identity, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #325 (line in Coconut source)
        if _coconut.bool():  #325 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #325 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_1)  #325 (line in Coconut source)
            if len(options) == 1:  #325 (line in Coconut source)
                return (0, _coconut_case_x_6.unwrap())  #325 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #326 (line in Coconut source)
            _coconut_case_x_7 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #326 (line in Coconut source)
            _coconut_case_i_1, value = option_for(env, options, _coconut_case_x_7)  #327 (line in Coconut source)
            return (_coconut_case_i_1, value)  #328 (line in Coconut source)
        _coconut_case_x_8 = _coconut_sentinel  #329 (line in Coconut source)
        fitting = [  #330 (line in Coconut source)
            i for is_exact in (True, False) for i, option in enumerate(options)  #331 (line in Coconut source)
            if _fits(env, is_exact, option, _simplified(option, _coconut_case_x_8))]  #332 (line in Coconut source)
        if not fitting:  #334 (line in Coconut source)
            raise SchemaError(  #335 (line in Coconut source)
                f"{_coconut_case_x_8!r} isn't any of {', '.join(map(typeName, options))}")  #336 (line in Coconut source)
        return (fitting[0], _coconut_case_x_8)  #338 (line in Coconut source)


else:  #319 (line in Coconut source)
    @_coconut_match_params('0 env, options, x', {"env": 'Resolve', "options": '_coconut.typing.Sequence[Schema]', "x": 'T.Any', "return": '(_coconut.typing.Tuple[int, T.Any])'})  #319 (line in Coconut source)
    def option_for(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #319 (line in Coconut source)
        """Which of a union's options something is, and what to write for that one."""  #319 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #319 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #319 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #319 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #319 (line in Coconut source)
        if not _coconut_match_check_2:  #322 (line in Coconut source)
            if _coconut_match_args_len == 3:  #322 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[2]  #322 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, InOption):  #322 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is InOption and _coconut.len(_coconut_match_temp_28) == 2 else _coconut_match_data_fields(_coconut_match_temp_28, InOption, 'InOption', 2)  #322 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #322 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_29[0]  #322 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_29[1]  #322 (line in Coconut source)
                        if not _coconut_match_kwargs:  #322 (line in Coconut source)
                            _coconut_match_check_2 = True  #322 (line in Coconut source)
            if _coconut_match_check_2:  #322 (line in Coconut source)
                i = _coconut_match_set_name_i  #322 (line in Coconut source)
                x = _coconut_match_set_name_x  #322 (line in Coconut source)

                return (i, x)  #322 (line in Coconut source)

        if not _coconut_match_check_2:  #323 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs):  #323 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[1]  #323 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2]  #323 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #323 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Left, 'Left', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #323 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_31[0]  #323 (line in Coconut source)
                        if not _coconut_match_kwargs:  #323 (line in Coconut source)
                            _coconut_match_check_2 = True  #323 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #323 (line in Coconut source)
                        _coconut_match_check_2 = None  #323 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_30, Left, 'Left', 1, ())  #323 (line in Coconut source)
            if _coconut_match_check_2:  #323 (line in Coconut source)
                options = _coconut_match_set_name_options  #323 (line in Coconut source)
                x = _coconut_match_set_name_x  #323 (line in Coconut source)
                if len(options) == 2:  #323 (line in Coconut source)

                    return (0, x)  #323 (line in Coconut source)
                else:  #323 (line in Coconut source)
                    _coconut_match_check_2 = False  #323 (line in Coconut source)

        if not _coconut_match_check_2:  #324 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("options" not in _coconut_match_kwargs):  #324 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[1]  #324 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[2]  #324 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #324 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Right, 'Right', 1)  # type: _coconut_matched_fields  #324 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #324 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33[0]  #324 (line in Coconut source)
                        if not _coconut_match_kwargs:  #324 (line in Coconut source)
                            _coconut_match_check_2 = True  #324 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #324 (line in Coconut source)
                        _coconut_match_check_2 = None  #324 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_32, Right, 'Right', 1, ())  #324 (line in Coconut source)
            if _coconut_match_check_2:  #324 (line in Coconut source)
                options = _coconut_match_set_name_options  #324 (line in Coconut source)
                x = _coconut_match_set_name_x  #324 (line in Coconut source)
                if len(options) == 2:  #324 (line in Coconut source)

                    return (1, x)  #324 (line in Coconut source)
                else:  #324 (line in Coconut source)
                    _coconut_match_check_2 = False  #324 (line in Coconut source)

        if not _coconut_match_check_2:  #325 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #325 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #325 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("options")  #325 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #325 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_34  #325 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_35, Identity):  #325 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_35  #325 (line in Coconut source)
                    if not _coconut_match_kwargs:  #325 (line in Coconut source)
                        _coconut_match_check_2 = True  #325 (line in Coconut source)
            if _coconut_match_check_2:  #325 (line in Coconut source)
                options = _coconut_match_set_name_options  #325 (line in Coconut source)
                x = _coconut_match_set_name_x  #325 (line in Coconut source)
                if len(options) == 1:  #325 (line in Coconut source)

                    return (0, x.unwrap())  #325 (line in Coconut source)
                else:  #325 (line in Coconut source)
                    _coconut_match_check_2 = False  #325 (line in Coconut source)

        if not _coconut_match_check_2:  #326 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #326 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("env" not in _coconut_match_kwargs) and ("options" not in _coconut_match_kwargs):  #326 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #326 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_args[1]  #326 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2]  #326 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #326 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, Just, 'Just', 1)  # type: _coconut_matched_fields  #326 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #326 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_37[0]  #326 (line in Coconut source)
                        if not _coconut_match_kwargs:  #326 (line in Coconut source)
                            _coconut_match_check_2 = True  #326 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #326 (line in Coconut source)
                        _coconut_match_check_2 = None  #326 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_36, Just, 'Just', 1, ())  #326 (line in Coconut source)
            if _coconut_match_check_2:  #326 (line in Coconut source)
                env = _coconut_match_set_name_env  #326 (line in Coconut source)
                options = _coconut_match_set_name_options  #326 (line in Coconut source)
                x = _coconut_match_set_name_x  #326 (line in Coconut source)

                i, value = option_for(env, options, x)  #327 (line in Coconut source)
                return (i, value)  #328 (line in Coconut source)

        if not _coconut_match_check_2:  #329 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #329 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("env" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #329 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("env")  #329 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("options")  #329 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #329 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_38  #329 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_39  #329 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_40  #329 (line in Coconut source)
                if not _coconut_match_kwargs:  #329 (line in Coconut source)
                    _coconut_match_check_2 = True  #329 (line in Coconut source)
            if _coconut_match_check_2:  #329 (line in Coconut source)
                env = _coconut_match_set_name_env  #329 (line in Coconut source)
                options = _coconut_match_set_name_options  #329 (line in Coconut source)
                x = _coconut_match_set_name_x  #329 (line in Coconut source)

                fitting = [  #330 (line in Coconut source)
                    i for is_exact in (True, False) for i, option in enumerate(options)  #331 (line in Coconut source)
                    if _fits(env, is_exact, option, _simplified(option, x))]  #332 (line in Coconut source)
                if not fitting:  #334 (line in Coconut source)
                    raise SchemaError(  #335 (line in Coconut source)
                        f"{x!r} isn't any of {', '.join(map(typeName, options))}")  #336 (line in Coconut source)
                return (fitting[0], x)  #338 (line in Coconut source)



        if not _coconut_match_check_2:  #319 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def option_for', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #319 (line in Coconut source)




@_coconut_tco  #341 (line in Coconut source)
def _fits(env: Resolve, is_exact: bool, schema: Schema, x: T.Any) -> bool:  #341 (line in Coconut source)
    """Whether something looks like what a schema is for, by its type."""  #342 (line in Coconut source)
    # (a date, for example, is better for a schema that says that it's one)
    _coconut_where_is_meant_0 = lambda logical: not is_exact or (to_raw(logical, x) is not x) == (  #382 (line in Coconut source)
        logical is not None)  #383 (line in Coconut source)


    _coconut_case_match_to_2 = schema  #343 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #344 (line in Coconut source)
    if TYPE_CHECKING:  #344 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #344 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #344 (line in Coconut source)
        name = _coconut_sentinel  #344 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, NamedType if TYPE_CHECKING or _coconut_type(NamedType) is _coconut_type else _coconut_checkable(NamedType)):  #344 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_match_fields(_coconut_case_match_to_2, NamedType, 'NamedType', 1)  # type: _coconut_matched_fields  #344 (line in Coconut source)
        if _coconut_match_temp_41 is not None:  #344 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_41[0]  #344 (line in Coconut source)
            _coconut_case_match_check_2 = True  #344 (line in Coconut source)
    if _coconut_case_match_check_2:  #344 (line in Coconut source)
        name = _coconut_match_set_name_name  #344 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #344 (line in Coconut source)
        return _coconut_tail_call_of(_fits)(env, is_exact, env(name), x)  #344 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #345 (line in Coconut source)
        if TYPE_CHECKING:  #345 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #345 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Null if TYPE_CHECKING or _coconut_type(Null) is _coconut_type else _coconut_checkable(Null)):  #345 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_match_fields(_coconut_case_match_to_2, Null, 'Null', 0)  # type: _coconut_matched_fields  #345 (line in Coconut source)
            if _coconut_match_temp_42 is not None:  #345 (line in Coconut source)
                _coconut_case_match_check_2 = True  #345 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #345 (line in Coconut source)
            return _coconut_tail_call_of(_is_null)(x)  #345 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #346 (line in Coconut source)
        if TYPE_CHECKING:  #346 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #346 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Boolean if TYPE_CHECKING or _coconut_type(Boolean) is _coconut_type else _coconut_checkable(Boolean)):  #346 (line in Coconut source)
            _coconut_match_temp_43 = _coconut_match_fields(_coconut_case_match_to_2, Boolean, 'Boolean', 0)  # type: _coconut_matched_fields  #346 (line in Coconut source)
            if _coconut_match_temp_43 is not None:  #346 (line in Coconut source)
                _coconut_case_match_check_2 = True  #346 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #346 (line in Coconut source)
            return (_coconut.isinstance)(x, bool)  #346 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #347 (line in Coconut source)
        if TYPE_CHECKING:  #347 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #347 (line in Coconut source)
            _coconut_match_set_name_logical = _coconut_sentinel  #347 (line in Coconut source)
            logical = _coconut_sentinel  #347 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Int if TYPE_CHECKING or _coconut_type(Int) is _coconut_type else _coconut_checkable(Int)):  #347 (line in Coconut source)
            _coconut_match_temp_44 = _coconut_match_fields(_coconut_case_match_to_2, Int, 'Int', 1)  # type: _coconut_matched_fields  #347 (line in Coconut source)
            if _coconut_match_temp_44 is not None:  #347 (line in Coconut source)
                _coconut_match_set_name_logical = _coconut_match_temp_44[0]  #347 (line in Coconut source)
                _coconut_case_match_check_2 = True  #347 (line in Coconut source)
        if _coconut_case_match_check_2:  #347 (line in Coconut source)
            logical = _coconut_match_set_name_logical  #347 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #347 (line in Coconut source)
            if TYPE_CHECKING:  #347 (line in Coconut source)
                return _is_whole(32, to_raw(logical, x)) and _coconut_where_is_meant_0(logical)  #347 (line in Coconut source)
            else:  #347 (line in Coconut source)
                _coconut_tail_operand_0 = _is_whole(32, to_raw(logical, x))  #347 (line in Coconut source)
                if not _coconut_tail_operand_0:  #347 (line in Coconut source)
                    return _coconut_tail_operand_0  #347 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_where_is_meant_0)(logical)  #347 (line in Coconut source)

    if _coconut_case_match_check_2 is False:  #348 (line in Coconut source)
        if TYPE_CHECKING:  #348 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #348 (line in Coconut source)
            _coconut_match_set_name_logical = _coconut_sentinel  #348 (line in Coconut source)
            logical = _coconut_sentinel  #348 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Long if TYPE_CHECKING or _coconut_type(Long) is _coconut_type else _coconut_checkable(Long)):  #348 (line in Coconut source)
            _coconut_match_temp_45 = _coconut_match_fields(_coconut_case_match_to_2, Long, 'Long', 1)  # type: _coconut_matched_fields  #348 (line in Coconut source)
            if _coconut_match_temp_45 is not None:  #348 (line in Coconut source)
                _coconut_match_set_name_logical = _coconut_match_temp_45[0]  #348 (line in Coconut source)
                _coconut_case_match_check_2 = True  #348 (line in Coconut source)
        if _coconut_case_match_check_2:  #348 (line in Coconut source)
            logical = _coconut_match_set_name_logical  #348 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #348 (line in Coconut source)
            if TYPE_CHECKING:  #348 (line in Coconut source)
                return _is_whole(64, to_raw(logical, x)) and _coconut_where_is_meant_0(logical)  #348 (line in Coconut source)
            else:  #348 (line in Coconut source)
                _coconut_tail_operand_0 = _is_whole(64, to_raw(logical, x))  #348 (line in Coconut source)
                if not _coconut_tail_operand_0:  #348 (line in Coconut source)
                    return _coconut_tail_operand_0  #348 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_where_is_meant_0)(logical)  #348 (line in Coconut source)

    if _coconut_case_match_check_2 is False:  #349 (line in Coconut source)
        if TYPE_CHECKING:  #349 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #349 (line in Coconut source)
        _coconut_case_match_check_2 = True  #349 (line in Coconut source)
        if _coconut_case_match_check_2:  #349 (line in Coconut source)
            _coconut_case_match_check_2 = False  #349 (line in Coconut source)
            if not _coconut_case_match_check_2:  #349 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Float if TYPE_CHECKING or _coconut_type(Float) is _coconut_type else _coconut_checkable(Float)):  #349 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_case_match_to_2, Float, 'Float', 0)  # type: _coconut_matched_fields  #349 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #349 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #349 (line in Coconut source)

            if not _coconut_case_match_check_2:  #349 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, Double if TYPE_CHECKING or _coconut_type(Double) is _coconut_type else _coconut_checkable(Double)):  #349 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_case_match_to_2, Double, 'Double', 0)  # type: _coconut_matched_fields  #349 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #349 (line in Coconut source)
                        _coconut_case_match_check_2 = True  #349 (line in Coconut source)

        if _coconut_case_match_check_2 is True:  #349 (line in Coconut source)
            return (_coconut.isinstance)(x, float) or not is_exact and ((_coconut.isinstance)(  #349 (line in Coconut source)
                x, int) and not (_coconut.isinstance)(x, bool))  #350 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #352 (line in Coconut source)
        if TYPE_CHECKING:  #352 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #352 (line in Coconut source)
            _coconut_match_set_name_logical = _coconut_sentinel  #352 (line in Coconut source)
            logical = _coconut_sentinel  #352 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, String if TYPE_CHECKING or _coconut_type(String) is _coconut_type else _coconut_checkable(String)):  #352 (line in Coconut source)
            _coconut_match_temp_48 = _coconut_match_fields(_coconut_case_match_to_2, String, 'String', 1)  # type: _coconut_matched_fields  #352 (line in Coconut source)
            if _coconut_match_temp_48 is not None:  #352 (line in Coconut source)
                _coconut_match_set_name_logical = _coconut_match_temp_48[0]  #352 (line in Coconut source)
                _coconut_case_match_check_2 = True  #352 (line in Coconut source)
        if _coconut_case_match_check_2:  #352 (line in Coconut source)
            logical = _coconut_match_set_name_logical  #352 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #352 (line in Coconut source)
            if TYPE_CHECKING:  #352 (line in Coconut source)
                return (_coconut.isinstance)(to_raw(logical, x), str) and _coconut_where_is_meant_0(logical)  #352 (line in Coconut source)
            else:  #352 (line in Coconut source)
                _coconut_tail_operand_0 = (_coconut.isinstance)(to_raw(logical, x), str)  #352 (line in Coconut source)
                if not _coconut_tail_operand_0:  #352 (line in Coconut source)
                    return _coconut_tail_operand_0  #352 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_where_is_meant_0)(logical)  #352 (line in Coconut source)

    if _coconut_case_match_check_2 is False:  #353 (line in Coconut source)
        if TYPE_CHECKING:  #353 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #353 (line in Coconut source)
            _coconut_match_set_name_logical = _coconut_sentinel  #353 (line in Coconut source)
            logical = _coconut_sentinel  #353 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Bytes if TYPE_CHECKING or _coconut_type(Bytes) is _coconut_type else _coconut_checkable(Bytes)):  #353 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_match_fields(_coconut_case_match_to_2, Bytes, 'Bytes', 1)  # type: _coconut_matched_fields  #353 (line in Coconut source)
            if _coconut_match_temp_49 is not None:  #353 (line in Coconut source)
                _coconut_match_set_name_logical = _coconut_match_temp_49[0]  #353 (line in Coconut source)
                _coconut_case_match_check_2 = True  #353 (line in Coconut source)
        if _coconut_case_match_check_2:  #353 (line in Coconut source)
            logical = _coconut_match_set_name_logical  #353 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #353 (line in Coconut source)
            return ((_coconut.isinstance)(x, bytes)  #354 (line in Coconut source)
                or logical is not None  #355 (line in Coconut source)
                and (_coconut.isinstance)(to_raw(logical, x), int))  #356 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #358 (line in Coconut source)
        if TYPE_CHECKING:  #358 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #358 (line in Coconut source)
            _coconut_match_set_name_size = _coconut_sentinel  #358 (line in Coconut source)
            _coconut_match_set_name_logical = _coconut_sentinel  #358 (line in Coconut source)
            size = _coconut_sentinel  #358 (line in Coconut source)
            logical = _coconut_sentinel  #358 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Fixed if TYPE_CHECKING or _coconut_type(Fixed) is _coconut_type else _coconut_checkable(Fixed)):  #358 (line in Coconut source)
            _coconut_match_temp_50 = _coconut_match_fields(_coconut_case_match_to_2, Fixed, 'Fixed', 4)  # type: _coconut_matched_fields  #358 (line in Coconut source)
            if _coconut_match_temp_50 is not None:  #358 (line in Coconut source)
                _coconut_match_set_name_size = _coconut_match_temp_50[1]  #358 (line in Coconut source)
                _coconut_match_set_name_logical = _coconut_match_temp_50[2]  #358 (line in Coconut source)
                _coconut_case_match_check_2 = True  #358 (line in Coconut source)
        if _coconut_case_match_check_2:  #358 (line in Coconut source)
            size = _coconut_match_set_name_size  #358 (line in Coconut source)
            logical = _coconut_match_set_name_logical  #358 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #358 (line in Coconut source)
            return ((_coconut.isinstance)(x, bytes) and len(x) == size  #359 (line in Coconut source)
                or logical is not None and (_coconut.isinstance)(to_raw(logical, x), int))  #360 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #362 (line in Coconut source)
        if TYPE_CHECKING:  #362 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #362 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #362 (line in Coconut source)
            _coconut_match_set_name_symbols = _coconut_sentinel  #362 (line in Coconut source)
            name = _coconut_sentinel  #362 (line in Coconut source)
            symbols = _coconut_sentinel  #362 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Enum if TYPE_CHECKING or _coconut_type(Enum) is _coconut_type else _coconut_checkable(Enum)):  #362 (line in Coconut source)
            _coconut_match_temp_51 = _coconut_match_fields(_coconut_case_match_to_2, Enum, 'Enum', 5)  # type: _coconut_matched_fields  #362 (line in Coconut source)
            if _coconut_match_temp_51 is not None:  #362 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_51[0]  #362 (line in Coconut source)
                _coconut_match_set_name_symbols = _coconut_match_temp_51[1]  #362 (line in Coconut source)
                _coconut_case_match_check_2 = True  #362 (line in Coconut source)
        if _coconut_case_match_check_2:  #362 (line in Coconut source)
            name = _coconut_match_set_name_name  #362 (line in Coconut source)
            symbols = _coconut_match_set_name_symbols  #362 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #362 (line in Coconut source)
            return symbol_of(x) in symbols and (  #362 (line in Coconut source)
                not is_exact or not (_coconut.isinstance)(x, str) and name == name_of(owner_of(type(x))))  #363 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #365 (line in Coconut source)
        if TYPE_CHECKING:  #365 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #365 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Array if TYPE_CHECKING or _coconut_type(Array) is _coconut_type else _coconut_checkable(Array)):  #365 (line in Coconut source)
            _coconut_match_temp_52 = _coconut_match_fields(_coconut_case_match_to_2, Array, 'Array', 1)  # type: _coconut_matched_fields  #365 (line in Coconut source)
            if _coconut_match_temp_52 is not None:  #365 (line in Coconut source)
                _coconut_case_match_check_2 = True  #365 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #365 (line in Coconut source)
            return _is_listed(x) and not _is_null(x)  #365 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #366 (line in Coconut source)
        if TYPE_CHECKING:  #366 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #366 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Map if TYPE_CHECKING or _coconut_type(Map) is _coconut_type else _coconut_checkable(Map)):  #366 (line in Coconut source)
            _coconut_match_temp_53 = _coconut_match_fields(_coconut_case_match_to_2, Map, 'Map', 1)  # type: _coconut_matched_fields  #366 (line in Coconut source)
            if _coconut_match_temp_53 is not None:  #366 (line in Coconut source)
                _coconut_case_match_check_2 = True  #366 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #366 (line in Coconut source)
            return (isinstance)(x, _abc.Mapping)  #366 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #367 (line in Coconut source)
        if TYPE_CHECKING:  #367 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #367 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #367 (line in Coconut source)
            _coconut_match_set_name_fields = _coconut_sentinel  #367 (line in Coconut source)
            name = _coconut_sentinel  #367 (line in Coconut source)
            fields = _coconut_sentinel  #367 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Record if TYPE_CHECKING or _coconut_type(Record) is _coconut_type else _coconut_checkable(Record)):  #367 (line in Coconut source)
            _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_2, Record, 'Record', 4)  # type: _coconut_matched_fields  #367 (line in Coconut source)
            if _coconut_match_temp_54 is not None:  #367 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_54[0]  #367 (line in Coconut source)
                _coconut_match_set_name_fields = _coconut_match_temp_54[1]  #367 (line in Coconut source)
                _coconut_case_match_check_2 = True  #367 (line in Coconut source)
        if _coconut_case_match_check_2:  #367 (line in Coconut source)
            name = _coconut_match_set_name_name  #367 (line in Coconut source)
            fields = _coconut_match_set_name_fields  #367 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #367 (line in Coconut source)
            return ({field.fldName for field in fields if field.fldDefault is None} <= set(x) <= {  #368 (line in Coconut source)
                    field.fldName for field in fields}  #369 (line in Coconut source)
                if (isinstance)(x, _abc.Mapping)  #371 (line in Coconut source)
                else has_fields(type(x)) and not (isinstance)(x, Polymorphic) and (  #372 (line in Coconut source)
                    name.baseName == name_of(type(x)).baseName if is_exact  #373 (line in Coconut source)
                    else {field.name for field in fields_of(type(x))} == {  #374 (line in Coconut source)
                        field.fldName for field in fields}))  #375 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #379 (line in Coconut source)
        if TYPE_CHECKING:  #379 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #379 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Union if TYPE_CHECKING or _coconut_type(Union) is _coconut_type else _coconut_checkable(Union)):  #379 (line in Coconut source)
            _coconut_match_temp_55 = _coconut_match_fields(_coconut_case_match_to_2, Union, 'Union', 1)  # type: _coconut_matched_fields  #379 (line in Coconut source)
            if _coconut_match_temp_55 is not None:  #379 (line in Coconut source)
                _coconut_case_match_check_2 = True  #379 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #379 (line in Coconut source)
            return False  #379 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #343 (line in Coconut source)
        if TYPE_CHECKING:  #343 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #343 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(NamedType, 1)[0] or NamedType) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Null, 0)[0] or Null) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Boolean, 0)[0] or Boolean) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Int, 1)[0] or Int) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Long, 1)[0] or Long) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Float, 0)[0] or Float) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Double, 0)[0] or Double) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(String, 1)[0] or String) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Bytes, 1)[0] or Bytes) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Fixed, 4)[0] or Fixed) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Enum, 5)[0] or Enum) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Array, 1)[0] or Array) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Map, 1)[0] or Map) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Record, 4)[0] or Record) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Union, 1)[0] or Union):  #343 (line in Coconut source)
                _coconut.match_already_handled()  #343 (line in Coconut source)
            else:  #343 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #343 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #343 (line in Coconut source)

    raise _coconut_MatchError('match schema:', _coconut_case_match_to_2)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fits)  #341 (line in Coconut source)


def _is_whole(bits: int, x: T.Any) -> bool:  #387 (line in Coconut source)
    return ((_coconut.isinstance)(x, int)  #388 (line in Coconut source)
        and not (_coconut.isinstance)(x, bool)  #389 (line in Coconut source)
        and -2**(bits - 1) <= x < 2**(bits - 1))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_whole)  #387 (line in Coconut source)


__all__ = [  #394 (line in Coconut source)
    "ToAvro",  #395 (line in Coconut source)
    "toAvro",  #396 (line in Coconut source)
    "writer",  #397 (line in Coconut source)
    "record",  #398 (line in Coconut source)
    "put_long",  #399 (line in Coconut source)
    "symbol_of",  #400 (line in Coconut source)
    "values_of",  #401 (line in Coconut source)
    "InOption",  #402 (line in Coconut source)
    "option_for"]  #403 (line in Coconut source)
