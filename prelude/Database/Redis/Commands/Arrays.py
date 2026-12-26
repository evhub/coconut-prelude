#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3a08c9b9

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/Redis/Commands/Arrays.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Commands.Arrays: sparse arrays (Redis 8.4).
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Database.Redis.Core import Returning  #9 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #9 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #10 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #11 (line in Coconut source)
from prelude.Database.Redis.Types import decode  #11 (line in Coconut source)
from prelude.Database.Redis.Types import flag  #11 (line in Coconut source)
from prelude.Database.Redis.Types import option  #11 (line in Coconut source)
from prelude.Database.Redis.Types import record  #11 (line in Coconut source)


class _coconut_union_ARGrepPredicate(_coconut.union_base):  #14 (line in Coconut source)
    """
    data ARGrepPredicate = ARGrepExact ByteString | ARGrepMatch ByteString |
        ARGrepGlob ByteString | ARGrepRegex ByteString
    """  #18 (line in Coconut source)
    __slots__ = ()  #14 (line in Coconut source)
    if TYPE_CHECKING:  #14 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ARGrepExact], _coconut.typing.Type[ARGrepMatch], _coconut.typing.Type[ARGrepGlob], _coconut.typing.Type[ARGrepRegex]], ...]]'  #14 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ARGrepPredicate]]'  #14 (line in Coconut source)
    else:  #14 (line in Coconut source)
        _coconut_union_variants = ('ARGrepExact', 'ARGrepMatch', 'ARGrepGlob', 'ARGrepRegex')  #14 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ARGrepPredicate = _coconut.class_named(_coconut_py_str('ARGrepPredicate'))(_coconut_union_ARGrepPredicate)  #14 (line in Coconut source)
class ARGrepExact(_coconut_union_ARGrepPredicate, _coconut.NamedTuple("ARGrepExact", [("x", 'ByteString')]), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('x',)  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        x: ByteString  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #19 (line in Coconut source)
class ARGrepMatch(_coconut_union_ARGrepPredicate, _coconut.NamedTuple("ARGrepMatch", [("x", 'ByteString')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('x',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        x: ByteString  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #20 (line in Coconut source)
class ARGrepGlob(_coconut_union_ARGrepPredicate, _coconut.NamedTuple("ARGrepGlob", [("x", 'ByteString')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('x',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        x: ByteString  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #21 (line in Coconut source)
class ARGrepRegex(_coconut_union_ARGrepPredicate, _coconut.NamedTuple("ARGrepRegex", [("x", 'ByteString')]), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('x',)  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        x: ByteString  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #22 (line in Coconut source)


if TYPE_CHECKING:  #14 (line in Coconut source)
    ARGrepPredicate = ARGrepExact | ARGrepMatch | ARGrepGlob | ARGrepRegex  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    _coconut_union_ARGrepPredicate.__union_variants__ = (ARGrepExact, ARGrepMatch, ARGrepGlob, ARGrepRegex)  #14 (line in Coconut source)
    _coconut_union_ARGrepPredicate.__union__ = _coconut_union_ARGrepPredicate  #14 (line in Coconut source)
    ARGrepPredicate = _coconut_union_ARGrepPredicate  #14 (line in Coconut source)

class _coconut_union_ARGrepCombine(_coconut.union_base):  #25 (line in Coconut source)
    """
    data ARGrepCombine = ARGrepAnd | ARGrepOr
    """  #28 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    if TYPE_CHECKING:  #25 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ARGrepAnd], _coconut.typing.Type[ARGrepOr]], ...]]'  #25 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ARGrepCombine]]'  #25 (line in Coconut source)
    else:  #25 (line in Coconut source)
        _coconut_union_variants = ('ARGrepAnd', 'ARGrepOr')  #25 (line in Coconut source)

    if TYPE_CHECKING:  #33 (line in Coconut source)
        def __encode__(self: ARGrepCombine) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #33 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #33 (line in Coconut source)
                if _coconut.isinstance(self, ARGrepAnd) or _coconut.isinstance(self, ARGrepOr):  #33 (line in Coconut source)
                    pass  #33 (line in Coconut source)
                else:  #33 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #33 (line in Coconut source)
            if _coconut.isinstance(self, ARGrepAnd):  #35 (line in Coconut source)
                return b"AND"  #35 (line in Coconut source)
            if _coconut.isinstance(self, ARGrepOr):  #36 (line in Coconut source)
                return b"OR"  #36 (line in Coconut source)


            raise _coconut.NotImplementedError  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #33 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #33 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #33 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #33 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
            if not _coconut_match_check_0:  #35 (line in Coconut source)
                if _coconut_match_args_len == 1:  #35 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #35 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, ARGrepAnd):  #35 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is ARGrepAnd and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, ARGrepAnd, 'ARGrepAnd', 0)  #35 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #35 (line in Coconut source)
                            if not _coconut_match_kwargs:  #35 (line in Coconut source)
                                _coconut_match_check_0 = True  #35 (line in Coconut source)
                if _coconut_match_check_0:  #35 (line in Coconut source)

                    return b"AND"  #35 (line in Coconut source)

            if not _coconut_match_check_0:  #36 (line in Coconut source)
                if _coconut_match_args_len == 1:  #36 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, ARGrepOr):  #36 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is ARGrepOr and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, ARGrepOr, 'ARGrepOr', 0)  #36 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)

                    return b"OR"  #36 (line in Coconut source)



            if _coconut_match_check_0 is False:  #33 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #33 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #25 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ARGrepCombine = _coconut.class_named(_coconut_py_str('ARGrepCombine'))(_coconut_union_ARGrepCombine)  #25 (line in Coconut source)
class ARGrepAnd(_coconut_union_ARGrepCombine, _coconut.collections.namedtuple("ARGrepAnd", ()), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

class ARGrepOr(_coconut_union_ARGrepCombine, _coconut.collections.namedtuple("ARGrepOr", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)


if TYPE_CHECKING:  #25 (line in Coconut source)
    ARGrepCombine = ARGrepAnd | ARGrepOr  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _coconut_union_ARGrepCombine.__union_variants__ = (ARGrepAnd, ARGrepOr)  #25 (line in Coconut source)
    _coconut_union_ARGrepCombine.__union__ = _coconut_union_ARGrepCombine  #25 (line in Coconut source)
    ARGrepCombine = _coconut_union_ARGrepCombine  #25 (line in Coconut source)

class ARGrepOpts(_coconut.NamedTuple("ARGrepOpts", [("arGrepCombine", 'Maybe[ARGrepCombine]'), ("arGrepLimit", 'Maybe[int]'), ("arGrepNoCase", 'bool')])):  #39 (line in Coconut source)
    """
    data ARGrepOpts = ARGrepOpts {..}
    """  #46 (line in Coconut source)


    #: defaultARGrepOpts :: ARGrepOpts
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('arGrepCombine', 'arGrepLimit', 'arGrepNoCase')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        arGrepCombine: Maybe[ARGrepCombine]  #39 (line in Coconut source)
        arGrepLimit: Maybe[int]  #39 (line in Coconut source)
        arGrepNoCase: bool  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arGrepCombine, arGrepLimit, arGrepNoCase,) = _coconut.data_field_getters(3)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    def __new__(cls,  #39 (line in Coconut source)
        arGrepCombine: Maybe[ARGrepCombine]=nothing,  #40 (line in Coconut source)
        arGrepLimit: Maybe[int]=nothing,  #41 (line in Coconut source)
        arGrepNoCase: bool=False):  #42 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (arGrepCombine, arGrepLimit, arGrepNoCase))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #39 (line in Coconut source)
        _field_defaults = {"arGrepCombine": __new__.__defaults__[0], "arGrepLimit": __new__.__defaults__[1], "arGrepNoCase": __new__.__defaults__[2]}  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arGrepCombine', 'arGrepLimit', 'arGrepNoCase'))  #39 (line in Coconut source)

defaultARGrepOpts: ARGrepOpts = ARGrepOpts()  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)


class ARLastItemsOpts(_coconut.NamedTuple("ARLastItemsOpts", [("arLastItemsReverse", 'bool')])):  #53 (line in Coconut source)
    """
    data ARLastItemsOpts = ARLastItemsOpts {..}
    """  #56 (line in Coconut source)


    #: defaultARLastItemsOpts :: ARLastItemsOpts
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('arLastItemsReverse',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        arLastItemsReverse: bool  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arLastItemsReverse,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    def __new__(cls, arLastItemsReverse: bool=False):  #53 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (arLastItemsReverse,))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #53 (line in Coconut source)
        _field_defaults = {"arLastItemsReverse": __new__.__defaults__[0]}  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arLastItemsReverse',))  #53 (line in Coconut source)

defaultARLastItemsOpts: ARLastItemsOpts = ARLastItemsOpts()  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)


class ARScanOpts(_coconut.NamedTuple("ARScanOpts", [("arScanLimit", 'Maybe[int]')])):  #63 (line in Coconut source)
    """
    data ARScanOpts = ARScanOpts {..}
    """  #66 (line in Coconut source)


    #: defaultARScanOpts :: ARScanOpts
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('arScanLimit',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        arScanLimit: Maybe[int]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arScanLimit,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    def __new__(cls, arScanLimit: Maybe[int]=nothing):  #63 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (arScanLimit,))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #63 (line in Coconut source)
        _field_defaults = {"arScanLimit": __new__.__defaults__[0]}  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arScanLimit',))  #63 (line in Coconut source)

defaultARScanOpts: ARScanOpts = ARScanOpts()  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)


class ARIndexValuePairsResponse(_coconut.NamedTuple("ARIndexValuePairsResponse", [("arIndexValuePairs", '_coconut.typing.Sequence[(_coconut.typing.Tuple[int, bytes])]')])):  #73 (line in Coconut source)
    """
    data ARIndexValuePairsResponse = ARIndexValuePairsResponse {..}
    """  #76 (line in Coconut source)

    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('arIndexValuePairs',)  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        arIndexValuePairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, bytes])]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arIndexValuePairs,) = _coconut.data_field_getters(1)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)

    @staticmethod  #78 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ARIndexValuePairsResponse]:  #79 (line in Coconut source)
        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[(_coconut.typing.Tuple[int, bytes])]  #80 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(ARIndexValuePairsResponse, decode(_coconut.Annotated['_coconut.typing.Sequence[(_coconut.tuple[int, bytes])]', _coconut_type_expr_0], r))  #80 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arIndexValuePairs',))  #79 (line in Coconut source)

class ARInfoResponse(_coconut.NamedTuple("ARInfoResponse", [("arInfoCount", 'int'), ("arInfoLength", 'int'), ("arInfoNextInsertIndex", 'int'), ("arInfoSlices", 'int'), ("arInfoDirectorySize", 'int'), ("arInfoSuperDirEntries", 'int'), ("arInfoSliceSize", 'int'), ("arInfoDenseSlices", 'Maybe[int]'), ("arInfoSparseSlices", 'Maybe[int]'), ("arInfoAvgDenseSize", 'Maybe[float]'), ("arInfoAvgDenseFill", 'Maybe[float]'), ("arInfoAvgSparseSize", 'Maybe[float]')])):  #84 (line in Coconut source)
    """
    data ARInfoResponse = ARInfoResponse {..}
    """  #100 (line in Coconut source)

    __slots__ = ()  #84 (line in Coconut source)
    _coconut_is_data = True  #84 (line in Coconut source)
    __match_args__ = ('arInfoCount', 'arInfoLength', 'arInfoNextInsertIndex', 'arInfoSlices', 'arInfoDirectorySize', 'arInfoSuperDirEntries', 'arInfoSliceSize', 'arInfoDenseSlices', 'arInfoSparseSlices', 'arInfoAvgDenseSize', 'arInfoAvgDenseFill', 'arInfoAvgSparseSize')  #84 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #84 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #84 (line in Coconut source)
    def __eq__(self, other):  #84 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #84 (line in Coconut source)
    def __hash__(self):  #84 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #84 (line in Coconut source)
    if not TYPE_CHECKING:  #84 (line in Coconut source)
        arInfoCount: int  #84 (line in Coconut source)
        arInfoLength: int  #84 (line in Coconut source)
        arInfoNextInsertIndex: int  #84 (line in Coconut source)
        arInfoSlices: int  #84 (line in Coconut source)
        arInfoDirectorySize: int  #84 (line in Coconut source)
        arInfoSuperDirEntries: int  #84 (line in Coconut source)
        arInfoSliceSize: int  #84 (line in Coconut source)
        arInfoDenseSlices: Maybe[int]  #84 (line in Coconut source)
        arInfoSparseSlices: Maybe[int]  #84 (line in Coconut source)
        arInfoAvgDenseSize: Maybe[float]  #84 (line in Coconut source)
        arInfoAvgDenseFill: Maybe[float]  #84 (line in Coconut source)
        arInfoAvgSparseSize: Maybe[float]  #84 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #84 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #84 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #84 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #84 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #84 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (arInfoCount, arInfoLength, arInfoNextInsertIndex, arInfoSlices, arInfoDirectorySize, arInfoSuperDirEntries, arInfoSliceSize, arInfoDenseSlices, arInfoSparseSlices, arInfoAvgDenseSize, arInfoAvgDenseFill, arInfoAvgSparseSize,) = _coconut.data_field_getters(12)  #84 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #84 (line in Coconut source)

    @staticmethod  #102 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def __decode__(r: Reply) -> Either[Reply, ARInfoResponse]:  #103 (line in Coconut source)
        return _coconut_tail_call_of(record)(  #103 (line in Coconut source)
            ARInfoResponse, [  #104 (line in Coconut source)
                "count",  #106 (line in Coconut source)
                "len",  #107 (line in Coconut source)
                "next-insert-index",  #108 (line in Coconut source)
                "slices",  #109 (line in Coconut source)
                "directory-size",  #110 (line in Coconut source)
                "super-dir-entries",  #111 (line in Coconut source)
                "slice-size",  #112 (line in Coconut source)
                "dense-slices",  #113 (line in Coconut source)
                "sparse-slices",  #114 (line in Coconut source)
                "avg-dense-size",  #115 (line in Coconut source)
                "avg-dense-fill",  #116 (line in Coconut source)
                "avg-sparse-size"],  #117 (line in Coconut source)
            r)  #119 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('arInfoCount', 'arInfoLength', 'arInfoNextInsertIndex', 'arInfoSlices', 'arInfoDirectorySize', 'arInfoSuperDirEntries', 'arInfoSliceSize', 'arInfoDenseSlices', 'arInfoSparseSlices', 'arInfoAvgDenseSize', 'arInfoAvgDenseFill', 'arInfoAvgSparseSize'))  #103 (line in Coconut source)

class _coconut_union_AROpValue(_coconut.union_base):  #123 (line in Coconut source)
    """
    data AROpValue = AROpSum | AROpMin | AROpMax
    """  #126 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    if TYPE_CHECKING:  #123 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AROpSum], _coconut.typing.Type[AROpMin], _coconut.typing.Type[AROpMax]], ...]]'  #123 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AROpValue]]'  #123 (line in Coconut source)
    else:  #123 (line in Coconut source)
        _coconut_union_variants = ('AROpSum', 'AROpMin', 'AROpMax')  #123 (line in Coconut source)

    if TYPE_CHECKING:  #132 (line in Coconut source)
        def __encode__(self: AROpValue) -> bytes:  # pyright: ignore[reportGeneralTypeIssues]  #132 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #132 (line in Coconut source)
                if _coconut.isinstance(self, AROpSum) or _coconut.isinstance(self, AROpMin) or _coconut.isinstance(self, AROpMax):  #132 (line in Coconut source)
                    pass  #132 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #132 (line in Coconut source)
            if _coconut.isinstance(self, AROpSum):  #134 (line in Coconut source)
                return b"SUM"  #134 (line in Coconut source)
            if _coconut.isinstance(self, AROpMin):  #135 (line in Coconut source)
                return b"MIN"  #135 (line in Coconut source)
            if _coconut.isinstance(self, AROpMax):  #136 (line in Coconut source)
                return b"MAX"  #136 (line in Coconut source)


            raise _coconut.NotImplementedError  #132 (line in Coconut source)
    else:  #132 (line in Coconut source)
        @_coconut_match_params('1 self', {"return": 'bytes'}, classdict=_coconut.locals())  #132 (line in Coconut source)
        def __encode__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #132 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #132 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #132 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #132 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #132 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #132 (line in Coconut source)
            if not _coconut_match_check_1:  #134 (line in Coconut source)
                if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #134 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, AROpSum):  #134 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is AROpSum and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, AROpSum, 'AROpSum', 0)  #134 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #134 (line in Coconut source)
                            if not _coconut_match_kwargs:  #134 (line in Coconut source)
                                _coconut_match_check_1 = True  #134 (line in Coconut source)
                if _coconut_match_check_1:  #134 (line in Coconut source)

                    return b"SUM"  #134 (line in Coconut source)

            if not _coconut_match_check_1:  #135 (line in Coconut source)
                if _coconut_match_args_len == 1:  #135 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #135 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, AROpMin):  #135 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is AROpMin and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, AROpMin, 'AROpMin', 0)  #135 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #135 (line in Coconut source)
                            if not _coconut_match_kwargs:  #135 (line in Coconut source)
                                _coconut_match_check_1 = True  #135 (line in Coconut source)
                if _coconut_match_check_1:  #135 (line in Coconut source)

                    return b"MIN"  #135 (line in Coconut source)

            if not _coconut_match_check_1:  #136 (line in Coconut source)
                if _coconut_match_args_len == 1:  #136 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #136 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, AROpMax):  #136 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is AROpMax and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, AROpMax, 'AROpMax', 0)  #136 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #136 (line in Coconut source)
                            if not _coconut_match_kwargs:  #136 (line in Coconut source)
                                _coconut_match_check_1 = True  #136 (line in Coconut source)
                if _coconut_match_check_1:  #136 (line in Coconut source)

                    return b"MAX"  #136 (line in Coconut source)



            if _coconut_match_check_1 is False:  #132 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __encode__', _coconut_match_args, _coconut_match_kwargs)  #132 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #123 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AROpValue = _coconut.class_named(_coconut_py_str('AROpValue'))(_coconut_union_AROpValue)  #123 (line in Coconut source)
class AROpSum(_coconut_union_AROpValue, _coconut.collections.namedtuple("AROpSum", ()), _coconut.union_variant):  #127 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ()  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)

class AROpMin(_coconut_union_AROpValue, _coconut.collections.namedtuple("AROpMin", ()), _coconut.union_variant):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ()  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)

class AROpMax(_coconut_union_AROpValue, _coconut.collections.namedtuple("AROpMax", ()), _coconut.union_variant):  #129 (line in Coconut source)
    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ()  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)


if TYPE_CHECKING:  #123 (line in Coconut source)
    AROpValue = AROpSum | AROpMin | AROpMax  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    _coconut_union_AROpValue.__union_variants__ = (AROpSum, AROpMin, AROpMax)  #123 (line in Coconut source)
    _coconut_union_AROpValue.__union__ = _coconut_union_AROpValue  #123 (line in Coconut source)
    AROpValue = _coconut_union_AROpValue  #123 (line in Coconut source)

class _coconut_union_AROpCount(_coconut.union_base):  #139 (line in Coconut source)
    """
    data AROpCount = AROpAnd | AROpOr | AROpXor | AROpMatch ByteString | AROpUsed
    """  #142 (line in Coconut source)
    __slots__ = ()  #139 (line in Coconut source)
    if TYPE_CHECKING:  #139 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[AROpAnd], _coconut.typing.Type[AROpOr], _coconut.typing.Type[AROpXor], _coconut.typing.Type[AROpMatch], _coconut.typing.Type[AROpUsed]], ...]]'  #139 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AROpCount]]'  #139 (line in Coconut source)
    else:  #139 (line in Coconut source)
        _coconut_union_variants = ('AROpAnd', 'AROpOr', 'AROpXor', 'AROpMatch', 'AROpUsed')  #139 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AROpCount = _coconut.class_named(_coconut_py_str('AROpCount'))(_coconut_union_AROpCount)  #139 (line in Coconut source)
class AROpAnd(_coconut_union_AROpCount, _coconut.collections.namedtuple("AROpAnd", ()), _coconut.union_variant):  #143 (line in Coconut source)
    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ()  #143 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)

class AROpOr(_coconut_union_AROpCount, _coconut.collections.namedtuple("AROpOr", ()), _coconut.union_variant):  #144 (line in Coconut source)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ()  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)

class AROpXor(_coconut_union_AROpCount, _coconut.collections.namedtuple("AROpXor", ()), _coconut.union_variant):  #145 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ()  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)

class AROpMatch(_coconut_union_AROpCount, _coconut.NamedTuple("AROpMatch", [("x", 'ByteString')]), _coconut.union_variant):  #146 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('x',)  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        x: ByteString  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #146 (line in Coconut source)
class AROpUsed(_coconut_union_AROpCount, _coconut.collections.namedtuple("AROpUsed", ()), _coconut.union_variant):  #147 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ()  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)



if TYPE_CHECKING:  #139 (line in Coconut source)
    AROpCount = AROpAnd | AROpOr | AROpXor | AROpMatch | AROpUsed  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    _coconut_union_AROpCount.__union_variants__ = (AROpAnd, AROpOr, AROpXor, AROpMatch, AROpUsed)  #139 (line in Coconut source)
    _coconut_union_AROpCount.__union__ = _coconut_union_AROpCount  #139 (line in Coconut source)
    AROpCount = _coconut_union_AROpCount  #139 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def arcount(key: ByteString) -> Returning[int]:  #150 (line in Coconut source)
    """
    arcount :: RedisCtx m f => ByteString -> m (f Integer)
    -- returns the number of non-empty elements in an array
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ARCOUNT", key])  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arcount)  #150 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def ardel(key: ByteString, indices: _coconut.typing.Sequence[int]) -> Returning[int]:  #158 (line in Coconut source)
    """
    ardel :: RedisCtx m f => ByteString -> NonEmpty Integer -> m (f Integer)
    -- deletes elements at the specified indices in an array
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ARDEL", key, *indices])  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ardel)  #158 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def argetrange(key: ByteString, start: int, end: int) -> Returning[_coconut.typing.Sequence[Maybe[bytes]]]:  #166 (line in Coconut source)
    """
    argetrange :: RedisCtx m f => ByteString -> Integer -> Integer -> m (f [Maybe ByteString])
    -- gets values in a range of indices
    """  #170 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[bytes]]  #171 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[Maybe[bytes]]', _coconut_type_expr_1], ["ARGETRANGE", key, start, end])  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argetrange)  #166 (line in Coconut source)


@_coconut_tco  #174 (line in Coconut source)
def argrep(  #174 (line in Coconut source)
    key: ByteString,  #175 (line in Coconut source)
    start: ByteString,  #176 (line in Coconut source)
    end: ByteString,  #177 (line in Coconut source)
    predicates: _coconut.typing.Sequence[ARGrepPredicate]  #178 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[int]]:  #179 (line in Coconut source)
    """
    argrep :: RedisCtx m f => ByteString -> ByteString -> ByteString -> NonEmpty ARGrepPredicate ->
        m (f [Integer])
    -- searches array elements in a range using textual predicates
    """  #184 (line in Coconut source)
    return _coconut_tail_call_of(argrepOpts)(key, start, end, predicates, defaultARGrepOpts)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argrep)  #174 (line in Coconut source)


if TYPE_CHECKING:  #188 (line in Coconut source)
    def _argrepPredicateArgs(predicate: ARGrepPredicate) -> T.List[T.Any]:  #188 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #188 (line in Coconut source)
            if _coconut.isinstance(predicate, ARGrepExact) or _coconut.isinstance(predicate, ARGrepMatch) or _coconut.isinstance(predicate, ARGrepGlob) or _coconut.isinstance(predicate, ARGrepRegex):  #188 (line in Coconut source)
                pass  #188 (line in Coconut source)
            else:  #188 (line in Coconut source)
                _coconut.match_must_be_total(predicate)  #188 (line in Coconut source)
        if _coconut.isinstance(predicate, ARGrepExact):  #190 (line in Coconut source)
            _coconut_case_value_0 = predicate.x  #190 (line in Coconut source)
            return ["EXACT", _coconut_case_value_0]  #190 (line in Coconut source)
        if _coconut.isinstance(predicate, ARGrepMatch):  #191 (line in Coconut source)
            _coconut_case_value_1 = predicate.x  #191 (line in Coconut source)
            return ["MATCH", _coconut_case_value_1]  #191 (line in Coconut source)
        if _coconut.isinstance(predicate, ARGrepGlob):  #192 (line in Coconut source)
            _coconut_case_pattern__0 = predicate.x  #192 (line in Coconut source)
            return ["GLOB", _coconut_case_pattern__0]  #192 (line in Coconut source)
        if _coconut.isinstance(predicate, ARGrepRegex):  #193 (line in Coconut source)
            _coconut_case_pattern__1 = predicate.x  #193 (line in Coconut source)
            return ["RE", _coconut_case_pattern__1]  #193 (line in Coconut source)


        raise _coconut.NotImplementedError  #188 (line in Coconut source)
else:  #188 (line in Coconut source)
    @_coconut_match_params('1 predicate', {"predicate": 'ARGrepPredicate', "return": 'T.List[T.Any]'})  #188 (line in Coconut source)
    def _argrepPredicateArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #188 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #188 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #188 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #188 (line in Coconut source)
        if not _coconut_match_check_2:  #190 (line in Coconut source)
            if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, ARGrepExact):  #190 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is ARGrepExact and _coconut.len(_coconut_match_temp_10) == 1 else _coconut_match_data_fields(_coconut_match_temp_10, ARGrepExact, 'ARGrepExact', 1)  #190 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #190 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_11[0]  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_2 = True  #190 (line in Coconut source)
            if _coconut_match_check_2:  #190 (line in Coconut source)
                value = _coconut_match_set_name_value  #190 (line in Coconut source)

                return ["EXACT", value]  #190 (line in Coconut source)

        if not _coconut_match_check_2:  #191 (line in Coconut source)
            if _coconut_match_args_len == 1:  #191 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, ARGrepMatch):  #191 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is ARGrepMatch and _coconut.len(_coconut_match_temp_12) == 1 else _coconut_match_data_fields(_coconut_match_temp_12, ARGrepMatch, 'ARGrepMatch', 1)  #191 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #191 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_13[0]  #191 (line in Coconut source)
                        if not _coconut_match_kwargs:  #191 (line in Coconut source)
                            _coconut_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_match_check_2:  #191 (line in Coconut source)
                value = _coconut_match_set_name_value  #191 (line in Coconut source)

                return ["MATCH", value]  #191 (line in Coconut source)

        if not _coconut_match_check_2:  #192 (line in Coconut source)
            if _coconut_match_args_len == 1:  #192 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, ARGrepGlob):  #192 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is ARGrepGlob and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, ARGrepGlob, 'ARGrepGlob', 1)  #192 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #192 (line in Coconut source)
                        _coconut_match_set_name_pattern_ = _coconut_match_temp_15[0]  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_2 = True  #192 (line in Coconut source)
            if _coconut_match_check_2:  #192 (line in Coconut source)
                pattern_ = _coconut_match_set_name_pattern_  #192 (line in Coconut source)

                return ["GLOB", pattern_]  #192 (line in Coconut source)

        if not _coconut_match_check_2:  #193 (line in Coconut source)
            if _coconut_match_args_len == 1:  #193 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, ARGrepRegex):  #193 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is ARGrepRegex and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, ARGrepRegex, 'ARGrepRegex', 1)  #193 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #193 (line in Coconut source)
                        _coconut_match_set_name_pattern_ = _coconut_match_temp_17[0]  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_2 = True  #193 (line in Coconut source)
            if _coconut_match_check_2:  #193 (line in Coconut source)
                pattern_ = _coconut_match_set_name_pattern_  #193 (line in Coconut source)

                return ["RE", pattern_]  #193 (line in Coconut source)



        if _coconut_match_check_2 is False:  #188 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _argrepPredicateArgs', _coconut_match_args, _coconut_match_kwargs)  #188 (line in Coconut source)




def _argrepOptsArgs(opts: ARGrepOpts) -> T.List[T.Any]:  #196 (line in Coconut source)
    return [  #197 (line in Coconut source)
        *option(opts.arGrepCombine),  #198 (line in Coconut source)
        *option(opts.arGrepLimit, "LIMIT"),  #199 (line in Coconut source)
        *flag(opts.arGrepNoCase, "NOCASE")]  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_argrepOptsArgs)  #196 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def argrepOpts(  #204 (line in Coconut source)
    key: ByteString,  #205 (line in Coconut source)
    start: ByteString,  #206 (line in Coconut source)
    end: ByteString,  #207 (line in Coconut source)
    predicates: _coconut.typing.Sequence[ARGrepPredicate],  #208 (line in Coconut source)
    opts: ARGrepOpts  #209 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[int]]:  #210 (line in Coconut source)
    """
    argrepOpts :: RedisCtx m f => ByteString -> ByteString -> ByteString -> NonEmpty
        ARGrepPredicate -> ARGrepOpts -> m (f [Integer])
    -- searches array elements in a range using textual predicates
    """  #215 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #216 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_2], [  #216 (line in Coconut source)
            "ARGREP",  #219 (line in Coconut source)
            key,  #220 (line in Coconut source)
            start,  #221 (line in Coconut source)
            end,  #222 (line in Coconut source)
            *flatten(map(_argrepPredicateArgs, predicates)),  #223 (line in Coconut source)
            *_argrepOptsArgs(opts)])  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argrepOpts)  #204 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def argrepWithValues(  #229 (line in Coconut source)
    key: ByteString,  #230 (line in Coconut source)
    start: ByteString,  #231 (line in Coconut source)
    end: ByteString,  #232 (line in Coconut source)
    predicates: _coconut.typing.Sequence[ARGrepPredicate]  #233 (line in Coconut source)
    ) -> Returning[ARIndexValuePairsResponse]:  #234 (line in Coconut source)
    """
    argrepWithValues :: RedisCtx m f => ByteString -> ByteString -> ByteString -> NonEmpty
        ARGrepPredicate -> m (f ARIndexValuePairsResponse)
    -- searches array elements in a range and returns matching index-value pairs
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(argrepWithValuesOpts)(key, start, end, predicates, defaultARGrepOpts)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argrepWithValues)  #229 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def argrepWithValuesOpts(  #243 (line in Coconut source)
    key: ByteString,  #244 (line in Coconut source)
    start: ByteString,  #245 (line in Coconut source)
    end: ByteString,  #246 (line in Coconut source)
    predicates: _coconut.typing.Sequence[ARGrepPredicate],  #247 (line in Coconut source)
    opts: ARGrepOpts  #248 (line in Coconut source)
    ) -> Returning[ARIndexValuePairsResponse]:  #249 (line in Coconut source)
    """
    argrepWithValuesOpts :: RedisCtx m f => ByteString -> ByteString -> ByteString -> NonEmpty
        ARGrepPredicate -> ARGrepOpts -> m (f ARIndexValuePairsResponse)
    -- searches array elements in a range and returns matching index-value pairs
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #255 (line in Coconut source)
        ARIndexValuePairsResponse, [  #256 (line in Coconut source)
            "ARGREP",  #258 (line in Coconut source)
            key,  #259 (line in Coconut source)
            start,  #260 (line in Coconut source)
            end,  #261 (line in Coconut source)
            *flatten(map(_argrepPredicateArgs, predicates)),  #262 (line in Coconut source)
            "WITHVALUES",  #263 (line in Coconut source)
            *_argrepOptsArgs(opts)])  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argrepWithValuesOpts)  #243 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def arinfo(key: ByteString) -> Returning[ARInfoResponse]:  #269 (line in Coconut source)
    """
    arinfo :: RedisCtx m f => ByteString -> m (f ARInfoResponse)
    -- returns metadata about an array
    """  #273 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(ARInfoResponse, ["ARINFO", key])  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arinfo)  #269 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def arinfoFull(key: ByteString) -> Returning[ARInfoResponse]:  #277 (line in Coconut source)
    """
    arinfoFull :: RedisCtx m f => ByteString -> m (f ARInfoResponse)
    -- returns extended metadata about an array
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(ARInfoResponse, ["ARINFO", key, "FULL"])  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arinfoFull)  #277 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def arinsert(key: ByteString, values: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #285 (line in Coconut source)
    """
    arinsert :: RedisCtx m f => ByteString -> NonEmpty ByteString -> m (f Integer)
    -- inserts one or more values at consecutive indices
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ARINSERT", key, *values])  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arinsert)  #285 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def arlastitems(key: ByteString, count: int) -> Returning[_coconut.typing.Sequence[Maybe[bytes]]]:  #293 (line in Coconut source)
    """
    arlastitems :: RedisCtx m f => ByteString -> Integer -> m (f [Maybe ByteString])
    -- returns the most recently inserted elements
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(arlastitemsOpts)(key, count, defaultARLastItemsOpts)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arlastitems)  #293 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def arlastitemsOpts(  #301 (line in Coconut source)
    key: ByteString,  #302 (line in Coconut source)
    count: int,  #303 (line in Coconut source)
    opts: ARLastItemsOpts  #304 (line in Coconut source)
    ) -> Returning[_coconut.typing.Sequence[Maybe[bytes]]]:  #305 (line in Coconut source)
    """
    arlastitemsOpts :: RedisCtx m f => ByteString -> Integer -> ARLastItemsOpts -> m (f [Maybe ByteString])
    -- returns the most recently inserted elements
    """  #309 (line in Coconut source)
    _coconut_type_expr_3 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[bytes]]  #310 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[Maybe[bytes]]', _coconut_type_expr_3],  #310 (line in Coconut source)
        ["ARLASTITEMS", key, count, *flag(opts.arLastItemsReverse, "REV")])  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arlastitemsOpts)  #301 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def arlen(key: ByteString) -> Returning[int]:  #316 (line in Coconut source)
    """
    arlen :: RedisCtx m f => ByteString -> m (f Integer)
    -- returns the length of an array (max index + 1)
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ARLEN", key])  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arlen)  #316 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def armget(key: ByteString, indices: _coconut.typing.Sequence[int]) -> Returning[_coconut.typing.Sequence[Maybe[bytes]]]:  #324 (line in Coconut source)
    """
    armget :: RedisCtx m f => ByteString -> NonEmpty Integer -> m (f [Maybe ByteString])
    -- gets values at multiple indices in an array
    """  #328 (line in Coconut source)
    _coconut_type_expr_4 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[Maybe[bytes]]  #329 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(_coconut.Annotated['_coconut.typing.Sequence[Maybe[bytes]]', _coconut_type_expr_4], ["ARMGET", key, *indices])  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(armget)  #324 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def arnext(key: ByteString) -> Returning[Maybe[int]]:  #332 (line in Coconut source)
    """
    arnext :: RedisCtx m f => ByteString -> m (f (Maybe Integer))
    -- returns the next index that `ARINSERT` would use
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[int], ["ARNEXT", key])  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arnext)  #332 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def aropValue(  #340 (line in Coconut source)
    key: ByteString,  #341 (line in Coconut source)
    start: int,  #342 (line in Coconut source)
    end: int,  #343 (line in Coconut source)
    operation: AROpValue  #344 (line in Coconut source)
    ) -> Returning[Maybe[bytes]]:  #345 (line in Coconut source)
    """
    aropValue :: RedisCtx m f => ByteString -> Integer -> Integer -> AROpValue -> m (f (Maybe ByteString))
    -- performs aggregate operations on array elements in a range and returns a
    --  string result
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[bytes], ["AROP", key, start, end, operation])  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aropValue)  #340 (line in Coconut source)


if TYPE_CHECKING:  #354 (line in Coconut source)
    def _aropCountArgs(operation: AROpCount) -> T.List[T.Any]:  #354 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #354 (line in Coconut source)
            if _coconut.isinstance(operation, AROpAnd) or _coconut.isinstance(operation, AROpOr) or _coconut.isinstance(operation, AROpXor) or _coconut.isinstance(operation, AROpMatch) or _coconut.isinstance(operation, AROpUsed):  #354 (line in Coconut source)
                pass  #354 (line in Coconut source)
            else:  #354 (line in Coconut source)
                _coconut.match_must_be_total(operation)  #354 (line in Coconut source)
        if _coconut.isinstance(operation, AROpAnd):  #356 (line in Coconut source)
            return ["AND",]  #356 (line in Coconut source)
        if _coconut.isinstance(operation, AROpOr):  #357 (line in Coconut source)
            return ["OR",]  #357 (line in Coconut source)
        if _coconut.isinstance(operation, AROpXor):  #358 (line in Coconut source)
            return ["XOR",]  #358 (line in Coconut source)
        if _coconut.isinstance(operation, AROpMatch):  #359 (line in Coconut source)
            value = operation.x  #359 (line in Coconut source)
            return ["MATCH", value]  #359 (line in Coconut source)
        if _coconut.isinstance(operation, AROpUsed):  #360 (line in Coconut source)
            return ["USED",]  #360 (line in Coconut source)


        raise _coconut.NotImplementedError  #354 (line in Coconut source)
else:  #354 (line in Coconut source)
    @_coconut_match_params('1 operation', {"operation": 'AROpCount', "return": 'T.List[T.Any]'})  #354 (line in Coconut source)
    def _aropCountArgs(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #354 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #354 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #354 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #354 (line in Coconut source)
        if not _coconut_match_check_3:  #356 (line in Coconut source)
            if _coconut_match_args_len == 1:  #356 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #356 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, AROpAnd):  #356 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is AROpAnd and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, AROpAnd, 'AROpAnd', 0)  #356 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #356 (line in Coconut source)
                        if not _coconut_match_kwargs:  #356 (line in Coconut source)
                            _coconut_match_check_3 = True  #356 (line in Coconut source)
            if _coconut_match_check_3:  #356 (line in Coconut source)

                return ["AND",]  #356 (line in Coconut source)

        if not _coconut_match_check_3:  #357 (line in Coconut source)
            if _coconut_match_args_len == 1:  #357 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #357 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, AROpOr):  #357 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is AROpOr and _coconut.len(_coconut_match_temp_20) == 0 else _coconut_match_data_fields(_coconut_match_temp_20, AROpOr, 'AROpOr', 0)  #357 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #357 (line in Coconut source)
                        if not _coconut_match_kwargs:  #357 (line in Coconut source)
                            _coconut_match_check_3 = True  #357 (line in Coconut source)
            if _coconut_match_check_3:  #357 (line in Coconut source)

                return ["OR",]  #357 (line in Coconut source)

        if not _coconut_match_check_3:  #358 (line in Coconut source)
            if _coconut_match_args_len == 1:  #358 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #358 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, AROpXor):  #358 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is AROpXor and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, AROpXor, 'AROpXor', 0)  #358 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #358 (line in Coconut source)
                        if not _coconut_match_kwargs:  #358 (line in Coconut source)
                            _coconut_match_check_3 = True  #358 (line in Coconut source)
            if _coconut_match_check_3:  #358 (line in Coconut source)

                return ["XOR",]  #358 (line in Coconut source)

        if not _coconut_match_check_3:  #359 (line in Coconut source)
            if _coconut_match_args_len == 1:  #359 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #359 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, AROpMatch):  #359 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is AROpMatch and _coconut.len(_coconut_match_temp_24) == 1 else _coconut_match_data_fields(_coconut_match_temp_24, AROpMatch, 'AROpMatch', 1)  #359 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #359 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_25[0]  #359 (line in Coconut source)
                        if not _coconut_match_kwargs:  #359 (line in Coconut source)
                            _coconut_match_check_3 = True  #359 (line in Coconut source)
            if _coconut_match_check_3:  #359 (line in Coconut source)
                value = _coconut_match_set_name_value  #359 (line in Coconut source)

                return ["MATCH", value]  #359 (line in Coconut source)

        if not _coconut_match_check_3:  #360 (line in Coconut source)
            if _coconut_match_args_len == 1:  #360 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #360 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, AROpUsed):  #360 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is AROpUsed and _coconut.len(_coconut_match_temp_26) == 0 else _coconut_match_data_fields(_coconut_match_temp_26, AROpUsed, 'AROpUsed', 0)  #360 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #360 (line in Coconut source)
                        if not _coconut_match_kwargs:  #360 (line in Coconut source)
                            _coconut_match_check_3 = True  #360 (line in Coconut source)
            if _coconut_match_check_3:  #360 (line in Coconut source)

                return ["USED",]  #360 (line in Coconut source)



        if _coconut_match_check_3 is False:  #354 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _aropCountArgs', _coconut_match_args, _coconut_match_kwargs)  #354 (line in Coconut source)




@_coconut_tco  #363 (line in Coconut source)
def aropCount(  #363 (line in Coconut source)
    key: ByteString,  #364 (line in Coconut source)
    start: int,  #365 (line in Coconut source)
    end: int,  #366 (line in Coconut source)
    operation: AROpCount  #367 (line in Coconut source)
    ) -> Returning[Maybe[int]]:  #368 (line in Coconut source)
    """
    aropCount :: RedisCtx m f => ByteString -> Integer -> Integer -> AROpCount -> m (f (Maybe Integer))
    -- performs aggregate operations on array elements in a range and returns an
    --  integer result
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Maybe[int], ["AROP", key, start, end, *_aropCountArgs(operation)])  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(aropCount)  #363 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def arring(key: ByteString, size: int, values: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #377 (line in Coconut source)
    """
    arring :: RedisCtx m f => ByteString -> Integer -> NonEmpty ByteString -> m (f Integer)
    -- inserts values into a ring buffer of specified size, wrapping and truncating
    --  as needed
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ARRING", key, size, *values])  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arring)  #377 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def arscan(  #386 (line in Coconut source)
    key: ByteString,  #387 (line in Coconut source)
    start: int,  #388 (line in Coconut source)
    end: int  #389 (line in Coconut source)
    ) -> Returning[ARIndexValuePairsResponse]:  #390 (line in Coconut source)
    """
    arscan :: RedisCtx m f => ByteString -> Integer -> Integer -> m (f ARIndexValuePairsResponse)
    -- iterates existing elements in a range, returning index-value pairs
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(arscanOpts)(key, start, end, defaultARScanOpts)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arscan)  #386 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def arscanOpts(  #398 (line in Coconut source)
    key: ByteString,  #399 (line in Coconut source)
    start: int,  #400 (line in Coconut source)
    end: int,  #401 (line in Coconut source)
    opts: ARScanOpts  #402 (line in Coconut source)
    ) -> Returning[ARIndexValuePairsResponse]:  #403 (line in Coconut source)
    """
    arscanOpts :: RedisCtx m f => ByteString -> Integer -> Integer -> ARScanOpts -> m (f
        ARIndexValuePairsResponse)
    -- iterates existing elements in a range, returning index-value pairs
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(  #409 (line in Coconut source)
        ARIndexValuePairsResponse,  #410 (line in Coconut source)
        ["ARSCAN", key, start, end, *option(opts.arScanLimit, "LIMIT")])  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arscanOpts)  #398 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def arseek(key: ByteString, index: int) -> Returning[bool]:  #415 (line in Coconut source)
    """
    arseek :: RedisCtx m f => ByteString -> Integer -> m (f Bool)
    -- sets the `ARINSERT` / `ARRING` cursor to a specific index
    """  #419 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(bool, ["ARSEEK", key, index])  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arseek)  #415 (line in Coconut source)


@_coconut_tco  #423 (line in Coconut source)
def arset(key: ByteString, index: int, values: _coconut.typing.Sequence[ByteString]) -> Returning[int]:  #423 (line in Coconut source)
    """
    arset :: RedisCtx m f => ByteString -> Integer -> NonEmpty ByteString -> m (f Integer)
    -- sets one or more contiguous values starting at an index in an array
    """  #427 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(int, ["ARSET", key, index, *values])  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arset)  #423 (line in Coconut source)


__all__ = [  #431 (line in Coconut source)
    "ARGrepPredicate",  #432 (line in Coconut source)
    "ARGrepExact",  #433 (line in Coconut source)
    "ARGrepMatch",  #434 (line in Coconut source)
    "ARGrepGlob",  #435 (line in Coconut source)
    "ARGrepRegex",  #436 (line in Coconut source)
    "ARGrepCombine",  #437 (line in Coconut source)
    "ARGrepAnd",  #438 (line in Coconut source)
    "ARGrepOr",  #439 (line in Coconut source)
    "ARGrepOpts",  #440 (line in Coconut source)
    "defaultARGrepOpts",  #441 (line in Coconut source)
    "ARLastItemsOpts",  #442 (line in Coconut source)
    "defaultARLastItemsOpts",  #443 (line in Coconut source)
    "ARScanOpts",  #444 (line in Coconut source)
    "defaultARScanOpts",  #445 (line in Coconut source)
    "ARIndexValuePairsResponse",  #446 (line in Coconut source)
    "ARInfoResponse",  #447 (line in Coconut source)
    "AROpValue",  #448 (line in Coconut source)
    "AROpSum",  #449 (line in Coconut source)
    "AROpMin",  #450 (line in Coconut source)
    "AROpMax",  #451 (line in Coconut source)
    "AROpCount",  #452 (line in Coconut source)
    "AROpAnd",  #453 (line in Coconut source)
    "AROpOr",  #454 (line in Coconut source)
    "AROpXor",  #455 (line in Coconut source)
    "AROpMatch",  #456 (line in Coconut source)
    "AROpUsed",  #457 (line in Coconut source)
    "arcount",  #458 (line in Coconut source)
    "ardel",  #459 (line in Coconut source)
    "argetrange",  #460 (line in Coconut source)
    "argrep",  #461 (line in Coconut source)
    "argrepOpts",  #462 (line in Coconut source)
    "argrepWithValues",  #463 (line in Coconut source)
    "argrepWithValuesOpts",  #464 (line in Coconut source)
    "arinfo",  #465 (line in Coconut source)
    "arinfoFull",  #466 (line in Coconut source)
    "arinsert",  #467 (line in Coconut source)
    "arlastitems",  #468 (line in Coconut source)
    "arlastitemsOpts",  #469 (line in Coconut source)
    "arlen",  #470 (line in Coconut source)
    "armget",  #471 (line in Coconut source)
    "arnext",  #472 (line in Coconut source)
    "aropValue",  #473 (line in Coconut source)
    "aropCount",  #474 (line in Coconut source)
    "arring",  #475 (line in Coconut source)
    "arscan",  #476 (line in Coconut source)
    "arscanOpts",  #477 (line in Coconut source)
    "arseek",  #478 (line in Coconut source)
    "arset"]  #479 (line in Coconut source)
