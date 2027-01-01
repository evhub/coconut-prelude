#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfd811139

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Env/Generic.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Env.Generic (the envparse package): a parser of environment variables from a
type.

    data Hello(
        name: T.Annotated[str, Help("Whom should I greet?")],
        count: T.Annotated[int, Help("How many times?")] = 1,
        quiet: bool = False,
    )

    parse(header("envparse example"), record(Hello))    # from NAME, COUNT, and QUIET

A field's variable is its name in capitals, without the name of its type if it
starts with that, and with an underscore between words. A field with a default
doesn't need its variable, and nor does a Maybe (or a str?), but it's still an
error for it to be wrong; a bool is whether it's set to something. Values are
written as they are for prelude.Options.Generic. A field that's another data type has its own fields'
variables, after its name: DB_HOST and DB_PORT for db: Database.

To read a type in another way, define __envField__, a static method that's given
the variable's name and Mods, and gives a Parser, or __envRecord__, which takes
nothing and gives the Parser for the whole type.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import dataclasses as _dataclasses  #25 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #26 (line in Coconut source)

from prelude.base.classes import asTypeOf  #28 (line in Coconut source)
from prelude.base.classes import fmap  #28 (line in Coconut source)
from prelude.base.classes import mempty  #28 (line in Coconut source)
from prelude.base.classes import pure  #28 (line in Coconut source)
from prelude.base.foldable import sequenceA  #29 (line in Coconut source)
from prelude.base.instances import defines  #30 (line in Coconut source)
from prelude.base.instances import method  #30 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #31 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #31 (line in Coconut source)
from prelude.base.show import show  #32 (line in Coconut source)
from prelude.base.types import Just  #33 (line in Coconut source)
from prelude.base.types import Left  #33 (line in Coconut source)
from prelude.base.types import Maybe  #33 (line in Coconut source)
from prelude.base.types import Right  #33 (line in Coconut source)
from prelude.base.types import either  #33 (line in Coconut source)
from prelude.base.types import maybe  #33 (line in Coconut source)
from prelude.base.types import nothing  #33 (line in Coconut source)
from prelude.Data.Aeson import camelTo2  #34 (line in Coconut source)
from prelude.Env import Mod  #35 (line in Coconut source)
from prelude.Env import Parser  #35 (line in Coconut source)
from prelude.Env import Reader  #35 (line in Coconut source)
from prelude.Env import UnreadError  #35 (line in Coconut source)
from prelude.Env import help  #35 (line in Coconut source)
from prelude.Env import prefixed  #35 (line in Coconut source)
from prelude.Env import switch  #35 (line in Coconut source)
from prelude.Env import unlessUnset  #35 (line in Coconut source)
from prelude.Env import var  #35 (line in Coconut source)
from prelude.Options.Generic import _is_single  #38 (line in Coconut source)
from prelude.Options.Generic import Help  #38 (line in Coconut source)
from prelude.Options.Generic import readField  #38 (line in Coconut source)
from prelude.typevars import TypeForm  #39 (line in Coconut source)
from prelude.util import _union_of  #40 (line in Coconut source)
from prelude.util import _union_variants  #40 (line in Coconut source)
from prelude.util import field_defaults  #40 (line in Coconut source)
from prelude.util import field_types  #40 (line in Coconut source)
from prelude.util import type_parts  #40 (line in Coconut source)
from prelude.util import unalias  #40 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #50 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def record(tp: TypeForm[_coconut_typevar_A_0]) -> Parser[_coconut_typevar_A_0]:  #50 (line in Coconut source)
    """
    class Record e a where
        record :: Parser e a
    -- the parser for a data type (or a dataclass, or a union, which is the
    --  first of its constructors that works)
    """  #56 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #58 (line in Coconut source)


    return _coconut_tail_call_of(_record)(_coconut_where_origin_0, _coconut_where_args_0)  #57 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #50 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def _always(x: T.Any) -> Parser[T.Any]:  #61 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(pure(x), switch(""))  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_always)  #61 (line in Coconut source)


if TYPE_CHECKING:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    def _record(origin: T.Any, args: _coconut.typing.Sequence[T.Any]) -> Parser[T.Any]:  #64 (line in Coconut source)

        _coconut_case_origin_0 = origin  #66 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__envRecord__"):  #69 (line in Coconut source)
            return method(_coconut_case_origin_0, "__envRecord__")(*args)  #70 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #71 (line in Coconut source)
        if _union_variants(_coconut_case_origin_1):  #71 (line in Coconut source)
            return reduce(  #72 (line in Coconut source)
                (_coconut_op_U3c_U7c_U3e), [_constructor(con, args, _coconut_case_origin_1) for con in _union_variants(_coconut_case_origin_1)])  #73 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #75 (line in Coconut source)
        if _is_record(_coconut_case_origin_2):  #75 (line in Coconut source)
            return _constructor(_coconut_case_origin_2, args, (_coconut_case_origin_2 if  #75 (line in Coconut source)
                (__coconut_none_coalesce_0__ := _union_of(_coconut_case_origin_2)) is None else __coconut_none_coalesce_0__))  #76 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #78 (line in Coconut source)
        raise TypeError(f"{_coconut_case_origin_3!r} isn't a data type")  #79 (line in Coconut source)


else:  #64 (line in Coconut source)
    @_coconut_tco  #64 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": '_coconut.typing.Sequence[T.Any]', "return": 'Parser[T.Any]'})  #64 (line in Coconut source)
    def _record(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #64 (line in Coconut source)
        if not _coconut_match_check_0:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #66 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #66 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #66 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_0  #66 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_1  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_0 = True  #66 (line in Coconut source)
            if _coconut_match_check_0:  #66 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #66 (line in Coconut source)
                args = _coconut_match_set_name_args  #66 (line in Coconut source)
                if (defines)(origin, "__envRecord__"):  #69 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__envRecord__"))(*args)  #70 (line in Coconut source)
                else:  #69 (line in Coconut source)
                    _coconut_match_check_0 = False  #66 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #71 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #71 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_2  #71 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_3  #71 (line in Coconut source)
                if not _coconut_match_kwargs:  #71 (line in Coconut source)
                    _coconut_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #71 (line in Coconut source)
                args = _coconut_match_set_name_args  #71 (line in Coconut source)
                if _union_variants(origin):  #71 (line in Coconut source)

                    return reduce(  #72 (line in Coconut source)
                        (_coconut_op_U3c_U7c_U3e), [_constructor(con, args, origin) for con in _union_variants(origin)])  #73 (line in Coconut source)
                else:  #71 (line in Coconut source)
                    _coconut_match_check_0 = False  #71 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #75 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #75 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_4  #75 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_5  #75 (line in Coconut source)
                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                    _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #75 (line in Coconut source)
                args = _coconut_match_set_name_args  #75 (line in Coconut source)
                if _is_record(origin):  #75 (line in Coconut source)

                    return _coconut_tail_call_of(_constructor)(origin, args, (origin if  #75 (line in Coconut source)
                        (__coconut_none_coalesce_0__ := _union_of(origin)) is None else __coconut_none_coalesce_0__))  #76 (line in Coconut source)
                else:  #75 (line in Coconut source)
                    _coconut_match_check_0 = False  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #78 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #78 (line in Coconut source)

                raise TypeError(f"{origin!r} isn't a data type")  #79 (line in Coconut source)



        if _coconut_match_check_0 is False:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _record', _coconut_match_args, _coconut_match_kwargs)  #64 (line in Coconut source)




@_coconut_tco  #82 (line in Coconut source)
def _is_record(origin: T.Any) -> bool:  #82 (line in Coconut source)
    if TYPE_CHECKING:  #83 (line in Coconut source)
        return (hasattr)(origin, "_fields") or _dataclasses.is_dataclass(origin)  #83 (line in Coconut source)
    else:  #83 (line in Coconut source)
        _coconut_tail_operand_0 = (hasattr)(origin, "_fields")  #83 (line in Coconut source)
        if _coconut_tail_operand_0:  #83 (line in Coconut source)
            return _coconut_tail_operand_0  #83 (line in Coconut source)
        return _coconut_tail_call_of(_dataclasses.is_dataclass)(origin)  #83 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_record)  #82 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _constructor(con: T.Any, args: _coconut.typing.Sequence[T.Any], owner: T.Any) -> Parser[T.Any]:  #86 (line in Coconut source)
    _coconut_where_tps_0 = field_types(con, tuple(args), owner, annotated=True)  #98 (line in Coconut source)
    _coconut_where_defaults_0 = field_defaults(con)  #99 (line in Coconut source)


    if _coconut_where_tps_0:  #95 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(lambda xs: con(*xs),  #95 (line in Coconut source)
            sequenceA([  #87 (line in Coconut source)
                _field(  #88 (line in Coconut source)
                    tp,  #89 (line in Coconut source)
                    _variable(con.__name__, name),  #90 (line in Coconut source)
                    mempty,  #91 (line in Coconut source)
                    Just(_coconut_where_defaults_0[name]) if name in _coconut_where_defaults_0 else nothing)  #92 (line in Coconut source)
                for name, tp in _coconut_where_tps_0.items()]))  #94 (line in Coconut source)
    return _coconut_tail_call_of(_always)(con())  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constructor)  #86 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _variable(con: str, name: str) -> str:  #102 (line in Coconut source)
    """The name of a field's variable."""  #103 (line in Coconut source)
    _coconut_where_rest_0 = (name[len(con):] if name.startswith(con.lower()) else name).strip("_")  #105 (line in Coconut source)


    return _coconut_tail_call_of((camelTo2("_", _coconut_where_rest_0) or camelTo2("_", name)).upper)()  #104 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_variable)  #102 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def field(tp: TypeForm[_coconut_typevar_A_1], name: str, mod: Mod=mempty) -> Parser[_coconut_typevar_A_1]:  #108 (line in Coconut source)
    """
    class Field e a where
        field :: String -> Maybe String -> Parser e a
    -- the parser for a single variable
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(_field)(tp, name, mod, nothing)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #108 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _field(tp: T.Any, name: str, mod: T.Any, default: Maybe[T.Any]) -> Parser[T.Any]:  #117 (line in Coconut source)
    while True:  #117 (line in Coconut source)
        bare = unalias(tp, True)  #118 (line in Coconut source)
        if T.get_origin(bare) is T.Annotated:  #119 (line in Coconut source)
            helps = [  #120 (line in Coconut source)
                help(note.text) for note in bare.__metadata__ if (isinstance)(note, Help)]  #121 (line in Coconut source)
            try:  #123 (line in Coconut source)
                _coconut_tre_check_0 = _field is _coconut_recursive_func_0  #123 (line in Coconut source)
            except _coconut.NameError:  #123 (line in Coconut source)
                _coconut_tre_check_0 = False  #123 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #123 (line in Coconut source)
                (tp, name, mod, default,) = (  #123 (line in Coconut source)
                    bare.__origin__,  #124 (line in Coconut source)
                    name,  #125 (line in Coconut source)
                    reduce((_coconut_op_U3c_U3e), helps, (asTypeOf)(mod, Mod(ident))),  #126 (line in Coconut source)
                    default,)  #127 (line in Coconut source)
                continue  #123 (line in Coconut source)
            else:  #123 (line in Coconut source)
                return _coconut_tail_call_of(_field)(  #123 (line in Coconut source)
                    bare.__origin__,  #124 (line in Coconut source)
                    name,  #125 (line in Coconut source)
                    reduce((_coconut_op_U3c_U3e), helps, (asTypeOf)(mod, Mod(ident))),  #126 (line in Coconut source)
                    default)  #127 (line in Coconut source)

        return _coconut_tail_call_of(_one)(*type_parts(bare), name, mod, default)  #129 (line in Coconut source)
        return None  #117 (line in Coconut source)


_coconut_recursive_func_0 = _field  #117 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #117 (line in Coconut source)


if TYPE_CHECKING:  #132 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    def _one(origin: T.Any, args: _coconut.typing.Sequence[T.Any], name: str, mod: T.Any, default: Maybe[T.Any]) -> Parser[T.Any]:  #132 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_origin_4 = origin  #140 (line in Coconut source)
        _coconut_case_mod_0 = mod  #140 (line in Coconut source)
        if (defines)(_coconut_case_origin_4, "__envField__"):  #140 (line in Coconut source)
            return _or(default, method(_coconut_case_origin_4, "__envField__")(name, _coconut_case_mod_0))  #141 (line in Coconut source)
        _coconut_case_item_0 = origin  #142 (line in Coconut source)
        _coconut_case_item_1 = default  #142 (line in Coconut source)
        if _coconut.bool():  #142 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Just)  #142 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_1))[0]  #142 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.bool) and _coconut_case_item_2 is True  #142 (line in Coconut source)
            raise TypeError(  #143 (line in Coconut source)
                f"{name} can't be on by default, since it's only off if it isn't set")  #144 (line in Coconut source)
        _coconut_case_item_3 = origin  #146 (line in Coconut source)
        if _coconut.bool():  #146 (line in Coconut source)
            return switch(name, mod)  #146 (line in Coconut source)
        _coconut_case_item_4 = origin  #147 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #147 (line in Coconut source)
        _coconut_case_item_5 = args  #147 (line in Coconut source)
        if _coconut.bool():  #147 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #147 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 1  #147 (line in Coconut source)
            tp = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #147 (line in Coconut source)
            return _or(  #148 (line in Coconut source)
                Just(maybe(nothing, ident, default)),  #149 (line in Coconut source)
                fmap(Just, _field(tp, name, mod, nothing)))  #150 (line in Coconut source)
        _coconut_case_item_6 = origin  #152 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #152 (line in Coconut source)
        _coconut_case_item_7 = args  #152 (line in Coconut source)
        if _coconut.bool():  #152 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #152 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) >= 1  #152 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[-1]  # pyright: ignore[reportGeneralTypeIssues]  #152 (line in Coconut source)
            tps = _coconut.list(_coconut_case_item_7)[0:-1]  #152 (line in Coconut source)
            return _or(  #153 (line in Coconut source)
                Just(maybe(None, ident, default)),  #154 (line in Coconut source)
                _field(T.Union[tuple(tps)], name, mod, nothing))  #155 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_sentinel  #157 (line in Coconut source)
        if _is_record(_coconut_case_origin_5) and not _is_single(_coconut_case_origin_5):  #163 (line in Coconut source)
            return _or(default, prefixed(name + "_", _record(_coconut_case_origin_5, args)))  #165 (line in Coconut source)
        _coconut_case_origin_6 = _coconut_case_default_0 = _coconut_sentinel  #166 (line in Coconut source)
        return _or(_coconut_case_default_0, var(_reader(_coconut_case_origin_6[tuple(args)] if args else _coconut_case_origin_6), name, mod))  #167 (line in Coconut source)


else:  #132 (line in Coconut source)
    @_coconut_tco  #132 (line in Coconut source)
    @_coconut_match_params('0 origin, args, name, mod, default', {"origin": 'T.Any', "args": '_coconut.typing.Sequence[T.Any]', "name": 'str', "mod": 'T.Any', "default": 'Maybe[T.Any]', "return": 'Parser[T.Any]'})  #132 (line in Coconut source)
    def _one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #132 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #132 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #132 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #132 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #132 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #132 (line in Coconut source)
        if not _coconut_match_check_1:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ("origin" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("mod" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("default" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #140 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #140 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("mod")  #140 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("default")  #140 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_6  #140 (line in Coconut source)
                _coconut_match_set_name_mod = _coconut_match_temp_7  #140 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_temp_8  #140 (line in Coconut source)
                if not _coconut_match_kwargs:  #140 (line in Coconut source)
                    _coconut_match_check_1 = True  #140 (line in Coconut source)
            if _coconut_match_check_1:  #140 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #140 (line in Coconut source)
                name = _coconut_match_set_name_name  #140 (line in Coconut source)
                mod = _coconut_match_set_name_mod  #140 (line in Coconut source)
                default = _coconut_match_set_name_default  #140 (line in Coconut source)
                if (defines)(origin, "__envField__"):  #140 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #140 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #140 (line in Coconut source)

                    return _coconut_tail_call_of(_or)(default, method(origin, "__envField__")(name, mod))  #141 (line in Coconut source)
                else:  #140 (line in Coconut source)
                    _coconut_match_check_1 = False  #140 (line in Coconut source)

        if not _coconut_match_check_1:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("name" not in _coconut_match_kwargs):  #142 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #142 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[2]  #142 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[4]  #142 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #142 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                        if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_10[0] is True):  #142 (line in Coconut source)
                            if not _coconut_match_kwargs:  #142 (line in Coconut source)
                                _coconut_match_check_1 = True  #142 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #142 (line in Coconut source)
                            _coconut_match_check_1 = None  #142 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_9, Just, 'Just', 1, ())  #142 (line in Coconut source)
            if _coconut_match_check_1:  #142 (line in Coconut source)
                name = _coconut_match_set_name_name  #142 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #142 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #142 (line in Coconut source)

                raise TypeError(  #143 (line in Coconut source)
                    f"{name} can't be on by default, since it's only off if it isn't set")  #144 (line in Coconut source)

        if not _coconut_match_check_1:  #146 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #146 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("name" not in _coconut_match_kwargs) and ("mod" not in _coconut_match_kwargs):  #146 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #146 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[2]  #146 (line in Coconut source)
                    _coconut_match_set_name_mod = _coconut_match_args[3]  #146 (line in Coconut source)
                    if not _coconut_match_kwargs:  #146 (line in Coconut source)
                        _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)
                name = _coconut_match_set_name_name  #146 (line in Coconut source)
                mod = _coconut_match_set_name_mod  #146 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #146 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #146 (line in Coconut source)

                return _coconut_tail_call_of(switch)(name, mod)  #146 (line in Coconut source)

        if not _coconut_match_check_1:  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #147 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("mod" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("default" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                if _coconut_match_args[0] == Maybe:  #147 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #147 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #147 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("mod")  #147 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("default")  #147 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 1):  #147 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_11[0]  #147 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_12  #147 (line in Coconut source)
                        _coconut_match_set_name_mod = _coconut_match_temp_13  #147 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_14  #147 (line in Coconut source)
                        if not _coconut_match_kwargs:  #147 (line in Coconut source)
                            _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #147 (line in Coconut source)
                name = _coconut_match_set_name_name  #147 (line in Coconut source)
                mod = _coconut_match_set_name_mod  #147 (line in Coconut source)
                default = _coconut_match_set_name_default  #147 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #147 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #147 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #147 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==Maybe, (tp,), name, mod, default)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #147 (line in Coconut source)

                return _coconut_tail_call_of(_or)(  #148 (line in Coconut source)
                    Just(maybe(nothing, ident, default)),  #149 (line in Coconut source)
                    fmap(Just, _field(tp, name, mod, nothing)))  #150 (line in Coconut source)

        if not _coconut_match_check_1:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 5) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("mod" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("default" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                if (_coconut_match_args[0] == T.Union) and ((not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0))):  #152 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #152 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #152 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("mod")  #152 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("default")  #152 (line in Coconut source)
                    if (_coconut.len(_coconut_match_temp_15) >= 1) and (_coconut_match_temp_15[-1] == type(None)):  #152 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_16  #152 (line in Coconut source)
                        _coconut_match_set_name_mod = _coconut_match_temp_17  #152 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_18  #152 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_15[:-1]  #152 (line in Coconut source)
                        _coconut_match_set_name_tps = _coconut_match_temp_19  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_1 = True  #152 (line in Coconut source)
            if _coconut_match_check_1:  #152 (line in Coconut source)
                tps = _coconut_match_set_name_tps  #152 (line in Coconut source)
                name = _coconut_match_set_name_name  #152 (line in Coconut source)
                mod = _coconut_match_set_name_mod  #152 (line in Coconut source)
                default = _coconut_match_set_name_default  #152 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #152 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #152 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #152 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(==T.Union, (*tps, ==type(None)), name, mod, default)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)

                return _coconut_tail_call_of(_or)(  #153 (line in Coconut source)
                    Just(maybe(None, ident, default)),  #154 (line in Coconut source)
                    _field(T.Union[tuple(tps)], name, mod, nothing))  #155 (line in Coconut source)

        if not _coconut_match_check_1:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 5) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("default" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #157 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #157 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[2]  #157 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("default")  #157 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_temp_20  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_1 = True  #157 (line in Coconut source)
            if _coconut_match_check_1:  #157 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #157 (line in Coconut source)
                args = _coconut_match_set_name_args  #157 (line in Coconut source)
                name = _coconut_match_set_name_name  #157 (line in Coconut source)
                default = _coconut_match_set_name_default  #157 (line in Coconut source)
                if _is_record(origin) and not _is_single(origin):  #163 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #157 (line in Coconut source)
                        args, = _coconut_match_iterators_0.finish((0,), args)  #157 (line in Coconut source)

                    return _coconut_tail_call_of(_or)(default, prefixed(name + "_", _record(origin, args)))  #165 (line in Coconut source)
                else:  #163 (line in Coconut source)
                    _coconut_match_check_1 = False  #157 (line in Coconut source)

        if not _coconut_match_check_1:  #166 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #166 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len <= 5) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("name" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("mod" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("default" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #166 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #166 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("name")  #166 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("mod")  #166 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("default")  #166 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_21  #166 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_22  #166 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_23  #166 (line in Coconut source)
                _coconut_match_set_name_mod = _coconut_match_temp_24  #166 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_temp_25  #166 (line in Coconut source)
                if not _coconut_match_kwargs:  #166 (line in Coconut source)
                    _coconut_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_match_check_1:  #166 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #166 (line in Coconut source)
                args = _coconut_match_set_name_args  #166 (line in Coconut source)
                name = _coconut_match_set_name_name  #166 (line in Coconut source)
                mod = _coconut_match_set_name_mod  #166 (line in Coconut source)
                default = _coconut_match_set_name_default  #166 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #166 (line in Coconut source)
                    args, = _coconut_match_iterators_0.finish((0,), args)  #166 (line in Coconut source)

                return _coconut_tail_call_of(_or)(default, var(_reader(origin[tuple(args)] if args else origin), name, mod))  #167 (line in Coconut source)



        if not _coconut_match_check_1:  #132 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _one', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #132 (line in Coconut source)




def _reader(tp: T.Any) -> Reader[T.Any]:  #170 (line in Coconut source)
    """A single value, which can be anything that a command line's can be."""  #171 (line in Coconut source)
    return lambda s: either(lambda _: Left(UnreadError(show(s))), Right, readField(tp).run(s))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reader)  #170 (line in Coconut source)


def _or(default: Maybe[T.Any], p: Parser[T.Any]) -> Parser[T.Any]:  #175 (line in Coconut source)
    return reduce((flip(unlessUnset)), default, p)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_or)  #175 (line in Coconut source)


__all__ = ["record", "field", "Help"]  #179 (line in Coconut source)
