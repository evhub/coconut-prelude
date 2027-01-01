#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x10b05a20

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../prelude-source/Text/Numeral/Roman.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Numeral.Roman (the roman-numerals package): numbers as Roman numerals.

    toRoman(1984) == "MCMLXXXIV"
    fromRoman("XLII") == Just(42)

mkNumConfig makes other notations, whose symbols can be strs, bytes, or lists.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import error  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #15 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    class _coconut_data_fields_NumeralConfig(_coconut.typing.Tuple['_coconut_typevar_S_0', 'T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_S_0, T.Any]), ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_0]):  #15 (line in Coconut source)
        __match_args__ = ('ncZero', 'ncTable')  #15 (line in Coconut source)
        def __new__(cls, ncZero: '_coconut_typevar_S_0', ncTable: 'T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_S_0, T.Any]), ...]'):  #15 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #15 (line in Coconut source)
        @_coconut.property  #15 (line in Coconut source)
        def ncZero(self) -> '_coconut_typevar_S_0':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
        @_coconut.property  #15 (line in Coconut source)
        def ncTable(self) -> 'T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_S_0, T.Any]), ...]':  #15 (line in Coconut source)
            raise _coconut.NotImplementedError()  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    class _coconut_data_fields_NumeralConfig(_coconut.NamedTuple("NumeralConfig", [("ncZero", '_coconut_typevar_S_0'), ("ncTable", 'T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_S_0, T.Any]), ...]')]), _coconut.typing.Generic[_coconut_typevar_S_0]):  #15 (line in Coconut source)
        __slots__ = ()  #15 (line in Coconut source)
class NumeralConfig(_coconut_data_fields_NumeralConfig[_coconut_typevar_S_0], _coconut.typing.Generic[_coconut_typevar_S_0]):  #15 (line in Coconut source)
    """data NumeralConfig s n -- the symbol for zero, and the others with their values, largest first"""  #16 (line in Coconut source)


    __slots__ = ()  #15 (line in Coconut source)
    _coconut_is_data = True  #15 (line in Coconut source)
    __match_args__ = ('ncZero', 'ncTable')  #15 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #15 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #15 (line in Coconut source)
    def __eq__(self, other):  #15 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #15 (line in Coconut source)
    def __hash__(self):  #15 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #15 (line in Coconut source)
    if not TYPE_CHECKING:  #15 (line in Coconut source)
        ncZero: _coconut_typevar_S_0  #15 (line in Coconut source)
        ncTable: T.Tuple[(_coconut.typing.Tuple[_coconut_typevar_S_0, T.Any]), ...]  #15 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #15 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #15 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #15 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #15 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #15 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ncZero, ncTable,) = _coconut.data_field_getters(2)  #15 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #15 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ncZero', 'ncTable'))  #15 (line in Coconut source)

_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #19 (line in Coconut source)

def mkNumConfig(zero: _coconut_typevar_S_1, one: _coconut_typevar_S_1, table: _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_S_1, T.Any])]) -> NumeralConfig[_coconut_typevar_S_1]:  #19 (line in Coconut source)
    """mkNumConfig :: (Ord n, Num n) => s -> s -> [(s, n)] -> NumeralConfig s n"""  #20 (line in Coconut source)
    return NumeralConfig(zero, tuple(sorted([(one, 1), *table], key=_coconut.operator.itemgetter((1)), reverse=True)))  #21 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkNumConfig)  #19 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #24 (line in Coconut source)

@_coconut_tco  #28 (line in Coconut source)
def convertTo(config: NumeralConfig[_coconut_typevar_S_2], n: T.Any) -> _coconut_typevar_S_2:  #24 (line in Coconut source)
    """
    convertTo :: (Monoid s, Ord n, Num n) => NumeralConfig s n -> n -> s
    -- the empty text if n is negative
    """  #28 (line in Coconut source)
    nothing_yet: T.Any = config.ncZero[:0]  # type: ignore  #29 (line in Coconut source)
    if n == 0:  #30 (line in Coconut source)
        return config.ncZero  #31 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        _coconut_lambda_0 = (  #34 (line in Coconut source)
            lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((  #33 (line in Coconut source)
                text + symbol * int(left // value), left % value)) for  #34 (line in Coconut source)
            [text, left] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [symbol, value] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #33 (line in Coconut source)
    else:  #32 (line in Coconut source)
        @_coconut_match_params('2 _coconut_match_arg_0, _coconut_match_arg_1')  #32 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #32 (line in Coconut source)
            if TYPE_CHECKING:  #32 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #32 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #32 (line in Coconut source)
                _coconut_match_set_name_symbol = _coconut_sentinel  #32 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #32 (line in Coconut source)
                text = _coconut_sentinel  #32 (line in Coconut source)
                left = _coconut_sentinel  #32 (line in Coconut source)
                symbol = _coconut_sentinel  #32 (line in Coconut source)
                value = _coconut_sentinel  #32 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #32 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #32 (line in Coconut source)
            if not (_coconut_match_args_len == 2):  #32 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((text, left), (symbol, value))', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #32 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[1]  #32 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #32 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((text, left), (symbol, value))', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #32 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((text, left), (symbol, value))', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_0[0]  #32 (line in Coconut source)
            _coconut_match_set_name_left = _coconut_match_temp_0[1]  #32 (line in Coconut source)
            _coconut_match_set_name_symbol = _coconut_match_temp_1[0]  #32 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_1[1]  #32 (line in Coconut source)
            if _coconut_match_kwargs:  #32 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((text, left), (symbol, value))', _coconut_match_args, _coconut_match_kwargs)  #32 (line in Coconut source)
            text = _coconut_match_set_name_text  #32 (line in Coconut source)
            left = _coconut_match_set_name_left  #32 (line in Coconut source)
            symbol = _coconut_match_set_name_symbol  #32 (line in Coconut source)
            value = _coconut_match_set_name_value  #32 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #32 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((text, left), (symbol, value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #32 (line in Coconut source)
            return (text + symbol * int(left // value), left % value)  #34 (line in Coconut source)

    text, rest = reduce(  #32 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0, _coconut_lambda_arg_1: ([((  #33 (line in Coconut source)
            text + symbol * int(left // value), left % value)) for  #34 (line in Coconut source)
        [text, left] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [symbol, value] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #33 (line in Coconut source)
        T.cast(T.Any, config.ncTable),  #36 (line in Coconut source)
        (nothing_yet, max(n, 0)))  #37 (line in Coconut source)
    if rest == 0:  #39 (line in Coconut source)
        return text  #39 (line in Coconut source)
    return _coconut_tail_call_of(error)("Roman.convertTo: out of symbols")  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertTo)  #24 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    def spStripPrefix(prefix: T.Any, xs: T.Any) -> Maybe[T.Any]:  #42 (line in Coconut source)
        """
    class StripPrefix s where
        spNull :: s -> Bool
        spStripPrefix :: s -> s -> Maybe s
    """  #42 (line in Coconut source)

        _coconut_case_prefix_0 = prefix  #49 (line in Coconut source)
        _coconut_case_xs_0 = xs  #49 (line in Coconut source)
        if _coconut_case_xs_0[:len(_coconut_case_prefix_0)] == _coconut_case_prefix_0:  #49 (line in Coconut source)
            return Just(_coconut_case_xs_0[len(_coconut_case_prefix_0):])  #49 (line in Coconut source)
        return nothing  #50 (line in Coconut source)


else:  #42 (line in Coconut source)
    @_coconut_tco  #42 (line in Coconut source)
    @_coconut_match_params('0 prefix, xs', {"prefix": 'T.Any', "xs": 'T.Any', "return": 'Maybe[T.Any]'})  #42 (line in Coconut source)
    def spStripPrefix(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #42 (line in Coconut source)
        """
    class StripPrefix s where
        spNull :: s -> Bool
        spStripPrefix :: s -> s -> Maybe s
    """  #42 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #42 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #42 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #42 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #42 (line in Coconut source)
        if not _coconut_match_check_0:  #49 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("prefix" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("prefix")  #49 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #49 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_match_temp_2  #49 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_3  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #49 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #49 (line in Coconut source)
                if xs[:len(prefix)] == prefix:  #49 (line in Coconut source)

                    return _coconut_tail_call_of(Just)(xs[len(prefix):])  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut_match_check_0 = False  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #50 (line in Coconut source)
            if _coconut_match_args_len == 2:  #50 (line in Coconut source)
                if not _coconut_match_kwargs:  #50 (line in Coconut source)
                    _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)

                return nothing  #50 (line in Coconut source)



        if _coconut_match_check_0 is False:  #42 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def spStripPrefix', _coconut_match_args, _coconut_match_kwargs)  #42 (line in Coconut source)




def spNull(xs: T.Any) -> bool:  #53 (line in Coconut source)
    """spNull :: StripPrefix s => s -> Bool"""  #54 (line in Coconut source)
    return not xs  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spNull)  #53 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #58 (line in Coconut source)

@_coconut_tco  #62 (line in Coconut source)
def convertFrom(config: NumeralConfig[_coconut_typevar_S_3], text: _coconut_typevar_S_3) -> Maybe[T.Any]:  #58 (line in Coconut source)
    """
    convertFrom :: (Monoid s, StripPrefix s, Eq s, Ord n, Num n) => NumeralConfig s n -> s -> Maybe n
    -- nothing unless it's just as convertTo would write it
    """  #62 (line in Coconut source)
    if text == config.ncZero:  #63 (line in Coconut source)
        return _coconut_tail_call_of(Just)(0)  #64 (line in Coconut source)
    n = _total(0, config.ncTable, text)  #65 (line in Coconut source)
    if n and convertTo(config, n) == text:  #66 (line in Coconut source)
        return _coconut_tail_call_of(Just)(n)  #66 (line in Coconut source)
    return nothing  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertFrom)  #58 (line in Coconut source)


if TYPE_CHECKING:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def _total(n: T.Any, table: T.Any, text: T.Any) -> T.Any:  #69 (line in Coconut source)
        """The sum of the symbols that text is made of, or None if there's anything else."""  #69 (line in Coconut source)

        _coconut_case_n_0 = n  #72 (line in Coconut source)
        _coconut_case_text_0 = text  #72 (line in Coconut source)
        if not _coconut_case_text_0:  #72 (line in Coconut source)
            return _coconut_case_n_0  #72 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((table,)))  #73 (line in Coconut source)
        if _coconut.isinstance(table, _coconut.abc.Sequence) and not _coconut.isinstance(table, (_coconut.str, _coconut.bytes)) and _coconut.len(table) == 0:  #73 (line in Coconut source)
            return None  #73 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((table,)))  #74 (line in Coconut source)
        if _coconut.isinstance(table, _coconut.abc.Sequence) and not _coconut.isinstance(table, (_coconut.str, _coconut.bytes)) and _coconut.len(table) >= 1 and _coconut.bool():  #74 (line in Coconut source)
            _coconut_case_item_0 = table[0]  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #74 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #74 (line in Coconut source)
            symbol = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)
            value = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)
            rest = _coconut.tuple(table)[1:]  #75 (line in Coconut source)
            return (_total(n, rest, text) if text[:len(symbol)] != symbol  #75 (line in Coconut source)
                else _total(n + value, ((symbol, value), *rest), text[len(symbol):]))  #76 (line in Coconut source)


        #: modernRoman :: (IsString s, Ord n, Num n) => NumeralConfig s n
        #: -- with subtraction: 4 is IV
        raise _coconut.NotImplementedError  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_match_params('2 n, table, text', {"n": 'T.Any', "table": 'T.Any', "text": 'T.Any', "return": 'T.Any'})  #69 (line in Coconut source)
    def _total(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)
        """The sum of the symbols that text is made of, or None if there's anything else."""  #69 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #69 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #69 (line in Coconut source)
        while True:  #69 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #69 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #69 (line in Coconut source)
            if not _coconut_match_check_1:  #72 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("n" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[0]  #72 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #72 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_4  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_1 = True  #72 (line in Coconut source)
                if _coconut_match_check_1:  #72 (line in Coconut source)
                    n = _coconut_match_set_name_n  #72 (line in Coconut source)
                    text = _coconut_match_set_name_text  #72 (line in Coconut source)
                    if not text:  #72 (line in Coconut source)

                        return n  #72 (line in Coconut source)
                    else:  #72 (line in Coconut source)
                        _coconut_match_check_1 = False  #72 (line in Coconut source)

            if not _coconut_match_check_1:  #73 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #73 (line in Coconut source)
                if _coconut_match_args_len == 3:  #73 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #73 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 0):  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_1 = True  #73 (line in Coconut source)
                if _coconut_match_check_1:  #73 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #73 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #73 (line in Coconut source)

                    return None  #73 (line in Coconut source)

            if not _coconut_match_check_1:  #74 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #74 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("n" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("text" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_args[0]  #74 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #74 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("text")  #74 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) >= 1):  #74 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_6[0]  #74 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_7  #74 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2):  #74 (line in Coconut source)
                            _coconut_match_set_name_symbol = _coconut_match_temp_8[0]  #74 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_8[1]  #74 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut.tuple(_coconut_match_temp_6)[1:]  #74 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_9  #74 (line in Coconut source)
                            if not _coconut_match_kwargs:  #74 (line in Coconut source)
                                _coconut_match_check_1 = True  #74 (line in Coconut source)
                if _coconut_match_check_1:  #74 (line in Coconut source)
                    n = _coconut_match_set_name_n  #74 (line in Coconut source)
                    symbol = _coconut_match_set_name_symbol  #74 (line in Coconut source)
                    value = _coconut_match_set_name_value  #74 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #74 (line in Coconut source)
                    text = _coconut_match_set_name_text  #74 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #74 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(n, ((symbol, value),) + rest, text)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)

                    if text[:len(symbol)] != symbol:  #75 (line in Coconut source)
                        try:  #75 (line in Coconut source)
                            _coconut_tre_check_0 = _total is _coconut_recursive_func_0  #75 (line in Coconut source)
                        except _coconut.NameError:  #75 (line in Coconut source)
                            _coconut_tre_check_0 = False  #75 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #75 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(n, rest, text)  #74 (line in Coconut source)
                            continue  #74 (line in Coconut source)
                        else:  #75 (line in Coconut source)
                            return _coconut_tail_call_of(_total)(n, rest, text)  #75 (line in Coconut source)
                    try:  #76 (line in Coconut source)
                        _coconut_tre_check_0 = _total is _coconut_recursive_func_0  #76 (line in Coconut source)
                    except _coconut.NameError:  #76 (line in Coconut source)
                        _coconut_tre_check_0 = False  #76 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #76 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(n + value, ((symbol, value), *rest), text[len(symbol):])  #74 (line in Coconut source)
                        continue  #74 (line in Coconut source)
                    else:  #76 (line in Coconut source)
                        return _coconut_tail_call_of(_total)(n + value, ((symbol, value), *rest), text[len(symbol):])  #76 (line in Coconut source)






            if _coconut_match_check_1 is False:  #69 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _total', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)
            return None  #69 (line in Coconut source)

    _coconut_recursive_func_0 = _total  #69 (line in Coconut source)



modernRoman: NumeralConfig[str] = mkNumConfig("", "I", [  #82 (line in Coconut source)
    ("IV", 4),  #83 (line in Coconut source)
    ("V", 5),  #84 (line in Coconut source)
    ("IX", 9),  #85 (line in Coconut source)
    ("X", 10),  #86 (line in Coconut source)
    ("XL", 40),  #87 (line in Coconut source)
    ("L", 50),  #88 (line in Coconut source)
    ("XC", 90),  #89 (line in Coconut source)
    ("C", 100),  #90 (line in Coconut source)
    ("CD", 400),  #91 (line in Coconut source)
    ("D", 500),  #92 (line in Coconut source)
    ("CM", 900),  #93 (line in Coconut source)
    ("M", 1000)])  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)

#: simpleRoman :: (IsString s, Ord n, Num n) => NumeralConfig s n
#: -- without it: 4 is IIII
simpleRoman: NumeralConfig[str] = mkNumConfig("", "I", [  #99 (line in Coconut source)
    ("V", 5),  #100 (line in Coconut source)
    ("X", 10),  #101 (line in Coconut source)
    ("L", 50),  #102 (line in Coconut source)
    ("C", 100),  #103 (line in Coconut source)
    ("D", 500),  #104 (line in Coconut source)
    ("M", 1000)])  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def toRoman(n: int) -> str:  #109 (line in Coconut source)
    """toRoman :: (IsString s, Monoid s, Ord n, Num n) => n -> s"""  #110 (line in Coconut source)
    return _coconut_tail_call_of(convertTo)(modernRoman, n)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRoman)  #109 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def fromRoman(text: str) -> Maybe[int]:  #114 (line in Coconut source)
    """fromRoman :: (IsString s, Monoid s, StripPrefix s, Eq s, Ord n, Num n) => s -> Maybe n"""  #115 (line in Coconut source)
    return _coconut_tail_call_of(convertFrom)(modernRoman, text)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromRoman)  #114 (line in Coconut source)


__all__ = [  #119 (line in Coconut source)
    "NumeralConfig",  #120 (line in Coconut source)
    "mkNumConfig",  #121 (line in Coconut source)
    "convertTo",  #122 (line in Coconut source)
    "spNull",  #123 (line in Coconut source)
    "spStripPrefix",  #124 (line in Coconut source)
    "convertFrom",  #125 (line in Coconut source)
    "modernRoman",  #126 (line in Coconut source)
    "simpleRoman",  #127 (line in Coconut source)
    "toRoman",  #128 (line in Coconut source)
    "fromRoman"]  #129 (line in Coconut source)
