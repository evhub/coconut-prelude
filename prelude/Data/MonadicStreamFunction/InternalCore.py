#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8ca7d7ac

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Data/MonadicStreamFunction/InternalCore.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.MonadicStreamFunction.InternalCore: monadic stream functions, and how
they're run.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import operator as _op  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import alt  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import empty  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.do_notation import _advance  #10 (line in Coconut source)
from prelude.base.do_notation import _Block  #10 (line in Coconut source)
import prelude.base.num as _num  #11 (line in Coconut source)
from prelude.base.num import FloatingNumber  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Control.Monad import foldM  #14 (line in Coconut source)
from prelude.Control.Monad.Fix import mfix  #15 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #18 (line in Coconut source)
if TYPE_CHECKING:  #18 (line in Coconut source)
    class _coconut_data_fields__Applied(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_B_0]):  #18 (line in Coconut source)
        __match_args__ = ('msf', 'x')  #18 (line in Coconut source)
        def __new__(cls, msf: 'T.Any', x: 'T.Any') -> '_Applied[_coconut.typing.Any]':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def msf(self) -> 'T.Any':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
        @_coconut.property  #18 (line in Coconut source)
        def x(self) -> 'T.Any':  #18 (line in Coconut source)
            raise _coconut.NotImplementedError()  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    class _coconut_data_fields__Applied(_coconut.NamedTuple("_Applied", [("msf", 'T.Any'), ("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_B_0]):  #18 (line in Coconut source)
        __slots__ = ()  #18 (line in Coconut source)
class _Applied(_coconut_data_fields__Applied[_coconut_typevar_B_0], _coconut.typing.Generic[_coconut_typevar_B_0]):  #18 (line in Coconut source)
    """An MSF and its input, to be awaited in a proc."""  #19 (line in Coconut source)

    __slots__ = ()  #18 (line in Coconut source)
    _coconut_is_data = True  #18 (line in Coconut source)
    __match_args__ = ('msf', 'x')  #18 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #18 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #18 (line in Coconut source)
    def __eq__(self, other):  #18 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #18 (line in Coconut source)
    def __hash__(self):  #18 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #18 (line in Coconut source)
    if not TYPE_CHECKING:  #18 (line in Coconut source)
        msf: T.Any  #18 (line in Coconut source)
        x: T.Any  #18 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #18 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #18 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #18 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #18 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #18 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #18 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (msf, x,) = _coconut.data_field_getters(2)  #18 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #18 (line in Coconut source)

    def __await__(self) -> T.Generator[T.Any, T.Any, _coconut_typevar_B_0]:  #21 (line in Coconut source)
        return (yield self)  #22 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('msf', 'x'))  #22 (line in Coconut source)

_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #25 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_Y_0 = _coconut.typing.TypeVar("_coconut_typevar_Y_0", infer_variance=True)  #84 (line in Coconut source)
if TYPE_CHECKING:  #25 (line in Coconut source)
    class _coconut_data_fields_MSF(_coconut.data_ops, _coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0, _coconut_typevar_B_1]):  #25 (line in Coconut source)
        __match_args__ = ('unMSF',)  #25 (line in Coconut source)
        def __new__(cls, unMSF: '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]') -> 'MSF[_coconut.typing.Any, _coconut_typevar_A_0, _coconut.typing.Any]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
        @_coconut.property  #25 (line in Coconut source)
        def unMSF(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]':  #25 (line in Coconut source)
            raise _coconut.NotImplementedError()  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    class _coconut_data_fields_MSF(_coconut.NamedTuple("MSF", [("unMSF", '_coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0, _coconut_typevar_B_1]):  #25 (line in Coconut source)
        __slots__ = ()  #25 (line in Coconut source)
class MSF(_coconut_data_fields_MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, _coconut_typevar_B_1], Monadic[_coconut_typevar_B_1], FloatingNumber, _coconut.typing.Generic[_coconut_typevar_M_0, _coconut_typevar_A_0, _coconut_typevar_B_1]):  #25 (line in Coconut source)
    """
    data MSF m a b = MSF {unMSF :: a -> m (b, MSF m a b)}
    -- a function with a memory and with effects: from an input to an action
    --  that gives an output, and the function for the next input. It's an
    --  Arrow (andThen, first, &&&, ...), an ArrowChoice, and an Applicative;
    --  an ArrowLoop if the monad has mfix, and an ArrowPlus and Alternative
    --  if it has alt; and a number if its outputs are. A plain function can
    --  be used wherever an MSF is wanted (it's arr of it)
    """  #34 (line in Coconut source)

    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('unMSF',)  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        unMSF: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unMSF,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #25 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #25 (line in Coconut source)
        __iter_getitem__ = None  #25 (line in Coconut source)

    @staticmethod  #36 (line in Coconut source)
    def __arr__(func: _coconut.typing.Callable[[T.Any], T.Any]) -> MSF[T.Any, T.Any, T.Any]:  #37 (line in Coconut source)
        _coconut_where_go_0 = MSF(lambda x: pure((func(x), _coconut_where_go_0)))  #39 (line in Coconut source)

        return _coconut_where_go_0  #38 (line in Coconut source)


    @_coconut_tco  #41 (line in Coconut source)
    def __andThen__(self, other: AnyMSF[_coconut_typevar_M_0, _coconut_typevar_B_1, _coconut_typevar_C_0]) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, _coconut_typevar_C_0]:  #41 (line in Coconut source)
        return _coconut_tail_call_of(_composed)(self, asMSF(other))  #42 (line in Coconut source)


    @_coconut_tco  #44 (line in Coconut source)
    def __first__(self) -> MSF[_coconut_typevar_M_0, (_coconut.typing.Tuple[_coconut_typevar_A_0, T.Any]), (_coconut.typing.Tuple[_coconut_typevar_B_1, T.Any])]:  #44 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                f = pair = _coconut.typing.cast(_coconut.typing.Any, None)  #45 (line in Coconut source)
            else:  #44 (line in Coconut source)
                try: f = _coconut_lambda_locals_0['f'] if 'f' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #44 (line in Coconut source)
                except _coconut.NameError: pass  #44 (line in Coconut source)
                try: pair = _coconut_lambda_locals_0['pair'] if 'pair' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #44 (line in Coconut source)
                except _coconut.NameError: pass  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(((y, pair[1]), after)) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #45 (line in Coconut source)
            else:  #44 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #44 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #44 (line in Coconut source)
                    if TYPE_CHECKING:  #44 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut.unmatched  #44 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut.unmatched  #44 (line in Coconut source)
                        y = _coconut.unmatched  #45 (line in Coconut source)
                        after = _coconut.unmatched  #45 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #44 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #44 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #44 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #44 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #44 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #44 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #44 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_0[0]  #44 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_0[1]  #44 (line in Coconut source)
                    if _coconut_match_kwargs:  #44 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #44 (line in Coconut source)
                    y = _coconut_match_set_name_y  #44 (line in Coconut source)
                    after = _coconut_match_set_name_after  #44 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #44 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #44 (line in Coconut source)
                    return ((y, pair[1]), after)  #45 (line in Coconut source)

            return _coconut_lambda_0  #44 (line in Coconut source)
        return _coconut_tail_call_of(morphGS)(  #44 (line in Coconut source)
            lambda f, pair: fmap((((lambda _coconut_lambda_arg_0: ([(((y, pair[1]), after)) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: f, lambda: pair, ))))), f(pair[0])), self)  #45 (line in Coconut source)


    def __left__(self) -> MSF[_coconut_typevar_M_0, Either[_coconut_typevar_A_0, T.Any], Either[_coconut_typevar_B_1, T.Any]]:  #48 (line in Coconut source)
        def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                e = _coconut.typing.cast(_coconut.typing.Any, None)  #48 (line in Coconut source)
            else:  #48 (line in Coconut source)
                try: e = _coconut_lambda_locals_1['e'] if 'e' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #48 (line in Coconut source)
                except _coconut.NameError: pass  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((Left(y), after.__left__())) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #49 (line in Coconut source)
            else:  #48 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #48 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
                    if TYPE_CHECKING:  #48 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut.unmatched  #48 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut.unmatched  #48 (line in Coconut source)
                        y = _coconut.unmatched  #49 (line in Coconut source)
                        after = _coconut.unmatched  #49 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #48 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #48 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #48 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #48 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #48 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1[0]  #48 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_1[1]  #48 (line in Coconut source)
                    if _coconut_match_kwargs:  #48 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)
                    y = _coconut_match_set_name_y  #48 (line in Coconut source)
                    after = _coconut_match_set_name_after  #48 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #48 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #48 (line in Coconut source)
                    return (Left(y), after.__left__())  #49 (line in Coconut source)

            return _coconut_lambda_1  #48 (line in Coconut source)
        return MSF(lambda e: (  #48 (line in Coconut source)
            fmap((((lambda _coconut_lambda_arg_0: ([((Left(y), after.__left__())) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: e, ))))), self.unMSF(e.x))  #49 (line in Coconut source)
            if (isinstance)(e, Left) else pure((e, self.__left__()))))  #50 (line in Coconut source)


    def __loop__(self) -> MSF[_coconut_typevar_M_0, T.Any, T.Any]:  #53 (line in Coconut source)
        """
        -- what's fed back is a thunk
        """  #56 (line in Coconut source)
        def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                x = _coconut.typing.cast(_coconut.typing.Any, None)  #57 (line in Coconut source)
            else:  #57 (line in Coconut source)
                try: x = _coconut_lambda_locals_2['x'] if 'x' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #57 (line in Coconut source)
                except _coconut.NameError: pass  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((y, after.__loop__())) for [_coconut_lambda_arg_0_0, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [y, _fed] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #58 (line in Coconut source)
            else:  #57 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #57 (line in Coconut source)
                def _coconut_lambda_2(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                    if TYPE_CHECKING:  #57 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut.unmatched  #57 (line in Coconut source)
                        _coconut_match_set_name__fed = _coconut.unmatched  #57 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut.unmatched  #57 (line in Coconut source)
                        y = _coconut.unmatched  #58 (line in Coconut source)
                        _fed = _coconut.unmatched  #58 (line in Coconut source)
                        after = _coconut.unmatched  #58 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #57 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #57 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #57 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (((y, _fed), after))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #57 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #57 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (((y, _fed), after))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2[0]  #57 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_2[1]  #57 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #57 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (((y, _fed), after))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_3[0]  #57 (line in Coconut source)
                    _coconut_match_set_name__fed = _coconut_match_temp_3[1]  #57 (line in Coconut source)
                    if _coconut_match_kwargs:  #57 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def (((y, _fed), after))', _coconut_match_args, _coconut_match_kwargs)  #57 (line in Coconut source)
                    y = _coconut_match_set_name_y  #57 (line in Coconut source)
                    _fed = _coconut_match_set_name__fed  #57 (line in Coconut source)
                    after = _coconut_match_set_name_after  #57 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #57 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((y, _fed), after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                    return (y, after.__loop__())  #58 (line in Coconut source)

            return _coconut_lambda_2  #57 (line in Coconut source)
        return MSF(lambda x: fmap(  #57 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((y, after.__loop__())) for [_coconut_lambda_arg_0_0, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [y, _fed] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, ))))),  #58 (line in Coconut source)
            mfix(lambda result: T.cast(T.Any, self).unMSF((x, lambda: result()[0][1])))))  #59 (line in Coconut source)


    @staticmethod  #62 (line in Coconut source)
    @_coconut_tco  #63 (line in Coconut source)
    def __pure__(x: _coconut_typevar_C_1) -> MSF[T.Any, T.Any, _coconut_typevar_C_1]:  #63 (line in Coconut source)
        return _coconut_tail_call_of(MSF.__arr__)(const(x))  #63 (line in Coconut source)


    @_coconut_tco  #65 (line in Coconut source)
    def __fmap__(  #65 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_B_1], _coconut_typevar_C_2]) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, _coconut_typevar_C_2]:  #66 (line in Coconut source)
        def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                f = x = _coconut.typing.cast(_coconut.typing.Any, None)  #66 (line in Coconut source)
            else:  #65 (line in Coconut source)
                try: f = _coconut_lambda_locals_3['f'] if 'f' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #65 (line in Coconut source)
                except _coconut.NameError: pass  #65 (line in Coconut source)
                try: x = _coconut_lambda_locals_3['x'] if 'x' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[1]()  #65 (line in Coconut source)
                except _coconut.NameError: pass  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((func(y), after)) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #66 (line in Coconut source)
            else:  #65 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #65 (line in Coconut source)
                def _coconut_lambda_3(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #65 (line in Coconut source)
                    if TYPE_CHECKING:  #65 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut.unmatched  #65 (line in Coconut source)
                        _coconut_match_set_name_after = _coconut.unmatched  #65 (line in Coconut source)
                        y = _coconut.unmatched  #66 (line in Coconut source)
                        after = _coconut.unmatched  #66 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #65 (line in Coconut source)
                    if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #65 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #65 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #65 (line in Coconut source)
                    if not (_coconut_match_args_len == 1):  #65 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #65 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #65 (line in Coconut source)
                    if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #65 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #65 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_4[0]  #65 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_4[1]  #65 (line in Coconut source)
                    if _coconut_match_kwargs:  #65 (line in Coconut source)
                        raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #65 (line in Coconut source)
                    y = _coconut_match_set_name_y  #65 (line in Coconut source)
                    after = _coconut_match_set_name_after  #65 (line in Coconut source)
                    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #65 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #65 (line in Coconut source)
                    return (func(y), after)  #66 (line in Coconut source)

            return _coconut_lambda_3  #65 (line in Coconut source)
        return _coconut_tail_call_of(morphGS)(  #65 (line in Coconut source)
            lambda f, x: fmap((((lambda _coconut_lambda_arg_0: ([((func(y), after)) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: f, lambda: x, ))))), f(x)), self)  #66 (line in Coconut source)


    @_coconut_tco  #69 (line in Coconut source)
    def __ap__(self, other: MSF[T.Any, _coconut_typevar_A_0, T.Any]) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #69 (line in Coconut source)
        return _coconut_tail_call_of(_both)(lambda f, x: f(x), self, other)  #70 (line in Coconut source)


    @staticmethod  #72 (line in Coconut source)
    def __empty__() -> MSF[T.Any, T.Any, T.Any]:  #73 (line in Coconut source)
        return MSF(const(empty))  #73 (line in Coconut source)


    def __alt__(self, other: MSF[T.Any, _coconut_typevar_A_0, _coconut_typevar_C_3]) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, _coconut.Union[_coconut_typevar_B_1, _coconut_typevar_C_3]]:  #75 (line in Coconut source)
        return MSF(  #75 (line in Coconut source)
            lambda x: alt(self.unMSF(x), asMSF(other).unMSF(x)))  #76 (line in Coconut source)


    def __call__(self, x: _coconut_typevar_A_0) -> _Applied[_coconut_typevar_B_1]:  #79 (line in Coconut source)
        """What it gives for x, to be awaited in a proc."""  #80 (line in Coconut source)
        return _Applied(self, x)  #81 (line in Coconut source)


    @staticmethod  #83 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def proc(func: _coconut.typing.Callable[[_coconut_typevar_X_0], T.Coroutine[T.Any, T.Any, _coconut_typevar_Y_0]]) -> MSF[T.Any, _coconut_typevar_X_0, _coconut_typevar_Y_0]:  #84 (line in Coconut source)
        """
        -- arrow notation: an MSF from an async function, which is run for each
        --  input. In it, y = await sf(x) is y <- sf -< x:
        --      @MSF.proc
        --      async def averages(x: float) -> float:
        --          total = await sumS(x)
        --          n = await count(())
        --          return total / n
        --  Each await is an MSF of its own, which goes on from one input to the
        --  next. As in Haskell, which one it is can't depend on the input: only
        --  the first one is used (switch is for changing it). One that isn't
        --  reached, because of an if, stays as it is.
        """  #97 (line in Coconut source)
        return _coconut_tail_call_of(_sampled)(func, {})  #98 (line in Coconut source)

    # Numbers:


    @_coconut_tco  #102 (line in Coconut source)
    def __add__(self, other: T.Any) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #102 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_op.add, self, other)  #102 (line in Coconut source)

    @_coconut_tco  #103 (line in Coconut source)
    def __radd__(self, other: T.Any) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #103 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_op.add, other, self)  #103 (line in Coconut source)

    @_coconut_tco  #104 (line in Coconut source)
    def __sub__(self, other: T.Any) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #104 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_op.sub, self, other)  #104 (line in Coconut source)

    @_coconut_tco  #105 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #105 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_op.sub, other, self)  #105 (line in Coconut source)

    @_coconut_tco  #106 (line in Coconut source)
    def __mul__(self, other: T.Any) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #106 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_op.mul, self, other)  #106 (line in Coconut source)

    @_coconut_tco  #107 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #107 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_op.mul, other, self)  #107 (line in Coconut source)


    @_coconut_tco  #109 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #109 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_op.truediv, self, other)  #110 (line in Coconut source)


    @_coconut_tco  #112 (line in Coconut source)
    def __rtruediv__(self, other: T.Any) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #112 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_op.truediv, other, self)  #113 (line in Coconut source)


    @_coconut_tco  #115 (line in Coconut source)
    def __pow__(self, other: T.Any) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #115 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_op.pow, self, other)  #115 (line in Coconut source)

    @_coconut_tco  #116 (line in Coconut source)
    def __rpow__(self, other: T.Any) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #116 (line in Coconut source)
        return _coconut_tail_call_of(_both)(_op.pow, other, self)  #116 (line in Coconut source)

    @_coconut_tco  #117 (line in Coconut source)
    def __neg__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #117 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, (_coconut_minus))  #117 (line in Coconut source)

    @_coconut_tco  #118 (line in Coconut source)
    def __abs__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #118 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, abs)  #118 (line in Coconut source)

    @_coconut_tco  #119 (line in Coconut source)
    def __exp__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #119 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, _num.exp)  #119 (line in Coconut source)

    @_coconut_tco  #120 (line in Coconut source)
    def __log__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #120 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, _num.log)  #120 (line in Coconut source)

    @_coconut_tco  #121 (line in Coconut source)
    def __sqrt__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #121 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, _num.sqrt)  #121 (line in Coconut source)

    @_coconut_tco  #122 (line in Coconut source)
    def __sin__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #122 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, _num.sin)  #122 (line in Coconut source)

    @_coconut_tco  #123 (line in Coconut source)
    def __cos__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #123 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, _num.cos)  #123 (line in Coconut source)

    @_coconut_tco  #124 (line in Coconut source)
    def __tan__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #124 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, _num.tan)  #124 (line in Coconut source)

    @_coconut_tco  #125 (line in Coconut source)
    def __asin__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #125 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, _num.asin)  #125 (line in Coconut source)

    @_coconut_tco  #126 (line in Coconut source)
    def __acos__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #126 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, _num.acos)  #126 (line in Coconut source)

    @_coconut_tco  #127 (line in Coconut source)
    def __atan__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #127 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, _num.atan)  #127 (line in Coconut source)

    @_coconut_tco  #128 (line in Coconut source)
    def __sinh__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #128 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, _num.sinh)  #128 (line in Coconut source)

    @_coconut_tco  #129 (line in Coconut source)
    def __cosh__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #129 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, _num.cosh)  #129 (line in Coconut source)

    @_coconut_tco  #130 (line in Coconut source)
    def __tanh__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #130 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, _num.tanh)  #130 (line in Coconut source)

    @_coconut_tco  #131 (line in Coconut source)
    def __asinh__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #131 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, _num.asinh)  #131 (line in Coconut source)

    @_coconut_tco  #132 (line in Coconut source)
    def __acosh__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #132 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, _num.acosh)  #132 (line in Coconut source)

    @_coconut_tco  #133 (line in Coconut source)
    def __atanh__(self) -> MSF[_coconut_typevar_M_0, _coconut_typevar_A_0, T.Any]:  #133 (line in Coconut source)
        return _coconut_tail_call_of(_mapped)(self, _num.atanh)  #133 (line in Coconut source)


    def __repr__(self) -> str:  #135 (line in Coconut source)
        return "<MSF>"  #135 (line in Coconut source)


    # what the functions of MSFs take, since any function can be one

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unMSF',))  #135 (line in Coconut source)

_coconut_typevar_M_1 = _coconut.typing.TypeVar("_coconut_typevar_M_1", infer_variance=True)  #139 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #139 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #139 (line in Coconut source)
if TYPE_CHECKING:  #139 (line in Coconut source)
    AnyMSF = _coconut.TypeAliasType("AnyMSF", '_coconut.typing.Union[MSF[_coconut_typevar_M_1, _coconut_typevar_A_1, _coconut_typevar_B_2], (_coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_2])]', type_params=(_coconut_typevar_M_1, _coconut_typevar_A_1, _coconut_typevar_B_2,))  # type: _coconut.typing.TypeAlias  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    AnyMSF = _coconut_type_alias('AnyMSF', '_coconut.typing.Union[MSF[_coconut_typevar_M_1, _coconut_typevar_A_1, _coconut_typevar_B_2], (_coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_2])]', _coconut.globals(), None, None, (_coconut_typevar_M_1, _coconut_typevar_A_1, _coconut_typevar_B_2,))  #139 (line in Coconut source)



if TYPE_CHECKING:  #142 (line in Coconut source)
    _coconut_typevar_M_2 = _coconut.typing.TypeVar("_coconut_typevar_M_2", infer_variance=True)  #142 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #142 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #142 (line in Coconut source)
    @_coconut.typing.overload  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def asMSF(msf: MSF[_coconut_typevar_M_2, _coconut_typevar_A_2, _coconut_typevar_B_3]) -> MSF[_coconut_typevar_M_2, _coconut_typevar_A_2, _coconut_typevar_B_3]:  #142 (line in Coconut source)
        """
    -- an MSF, or a function as one
    """  #142 (line in Coconut source)

        if _coconut.isinstance(msf, MSF):  #148 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(MSF[_coconut_typevar_M_2, _coconut_typevar_A_2, _coconut_typevar_B_3], None)), MSF) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(MSF, None)), _coconut.typing.cast(MSF[_coconut_typevar_M_2, _coconut_typevar_A_2, _coconut_typevar_B_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #148 (line in Coconut source)
            _coconut_case_msf_0 = msf  #148 (line in Coconut source)
            return _coconut_case_msf_0  #148 (line in Coconut source)
        raise _coconut.NotImplementedError  #149 (line in Coconut source)
    @_coconut.typing.overload  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def asMSF(func: AnyMSF[_coconut_typevar_M_2, _coconut_typevar_A_2, _coconut_typevar_B_3]) -> MSF[_coconut_typevar_M_2, _coconut_typevar_A_2, _coconut_typevar_B_3]:  #142 (line in Coconut source)
        """
    -- an MSF, or a function as one
    """  #142 (line in Coconut source)

        if _coconut.isinstance(func, MSF):  #148 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(AnyMSF[_coconut_typevar_M_2, _coconut_typevar_A_2, _coconut_typevar_B_3], None)), MSF) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(MSF, None)), _coconut.typing.cast(AnyMSF[_coconut_typevar_M_2, _coconut_typevar_A_2, _coconut_typevar_B_3], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #148 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(MSF[_coconut_typevar_M_2, _coconut_typevar_A_2, _coconut_typevar_B_3], None)), MSF) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(MSF[_coconut_typevar_M_2, _coconut_typevar_A_2, _coconut_typevar_B_3], None)), _coconut.typing.cast(MSF, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #148 (line in Coconut source)
            _coconut_case_msf_0 = func  #148 (line in Coconut source)
            return _coconut_case_msf_0  #148 (line in Coconut source)
        _coconut_case_func_0 = func  #149 (line in Coconut source)
        return MSF.__arr__(_coconut_case_func_0)  #149 (line in Coconut source)


    @_coconut_tco  #142 (line in Coconut source)
    def asMSF(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)
        """
    -- an MSF, or a function as one
    """  #142 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    @_coconut_match_params(('0 msf', '0 func'))  #142 (line in Coconut source)
    def asMSF(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #142 (line in Coconut source)
        """
    -- an MSF, or a function as one
    """  #142 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #142 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #142 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #142 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #142 (line in Coconut source)
        if not _coconut_match_check_0:  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #148 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("msf" in _coconut_match_kwargs)):  #148 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("msf")  #148 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_5, MSF):  #148 (line in Coconut source)
                    _coconut_match_set_name_msf = _coconut_match_temp_5  #148 (line in Coconut source)
                    if not _coconut_match_kwargs:  #148 (line in Coconut source)
                        _coconut_match_check_0 = True  #148 (line in Coconut source)
            if _coconut_match_check_0:  #148 (line in Coconut source)
                msf = _coconut_match_set_name_msf  #148 (line in Coconut source)

                return msf  #148 (line in Coconut source)

        if not _coconut_match_check_0:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #149 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  #149 (line in Coconut source)
                    _coconut_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_match_check_0:  #149 (line in Coconut source)
                func = _coconut_match_set_name_func  #149 (line in Coconut source)

                return _coconut_tail_call_of(MSF.__arr__)(func)  #149 (line in Coconut source)



        if _coconut_match_check_0 is False:  #142 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def asMSF[M, A, B]', _coconut_match_args, _coconut_match_kwargs)  #142 (line in Coconut source)




def _composed(before: MSF[T.Any, T.Any, T.Any], after: MSF[T.Any, T.Any, T.Any]) -> MSF:  #152 (line in Coconut source)
    def _coconut_lambda_builder_4(_coconut_lambda_locals_4, _coconut_lambda_refs_4):  #153 (line in Coconut source)
        if TYPE_CHECKING:  #153 (line in Coconut source)
            x = _coconut.typing.cast(_coconut.typing.Any, None)  #153 (line in Coconut source)
        else:  #153 (line in Coconut source)
            try: x = _coconut_lambda_locals_4['x'] if 'x' in _coconut_lambda_locals_4 else _coconut_lambda_refs_4()[0]()  #153 (line in Coconut source)
            except _coconut.NameError: pass  #153 (line in Coconut source)
        @_coconut_tco  #153 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #153 (line in Coconut source)
        def _coconut_lambda_4(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #153 (line in Coconut source)
                _coconut_match_set_name_before_next = _coconut.unmatched  #153 (line in Coconut source)
                y = _coconut.unmatched  #153 (line in Coconut source)
                before_next = _coconut.unmatched  #153 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #153 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, before_next))', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_args[0]  #153 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2)):  #153 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, before_next))', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_7[0]  #153 (line in Coconut source)
            _coconut_match_set_name_before_next = _coconut_match_temp_7[1]  #153 (line in Coconut source)
            if _coconut_match_kwargs:  #153 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, before_next))', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)
            y = _coconut_match_set_name_y  #153 (line in Coconut source)
            before_next = _coconut_match_set_name_before_next  #153 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #153 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, before_next))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #153 (line in Coconut source)
            def _coconut_lambda_builder_5(_coconut_lambda_locals_5, _coconut_lambda_refs_5):  #153 (line in Coconut source)
                if TYPE_CHECKING:  #153 (line in Coconut source)
                    x = _coconut.typing.cast(_coconut.typing.Any, None)  #153 (line in Coconut source)
                else:  #153 (line in Coconut source)
                    try: x = _coconut_lambda_locals_5['x'] if 'x' in _coconut_lambda_locals_5 else _coconut_lambda_refs_5()[0]()  #153 (line in Coconut source)
                    except _coconut.NameError: pass  #153 (line in Coconut source)
                if TYPE_CHECKING:  #153 (line in Coconut source)
                    _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([((z, _composed(before_next, after_next))) for [z, after_next] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #155 (line in Coconut source)
                else:  #153 (line in Coconut source)
                    @_coconut_match_params('1 _coconut_match_arg_0')  #153 (line in Coconut source)
                    def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)
                        if TYPE_CHECKING:  #153 (line in Coconut source)
                            _coconut_match_set_name_z = _coconut.unmatched  #153 (line in Coconut source)
                            _coconut_match_set_name_after_next = _coconut.unmatched  #153 (line in Coconut source)
                            z = _coconut.unmatched  #155 (line in Coconut source)
                            after_next = _coconut.unmatched  #155 (line in Coconut source)
                        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #155 (line in Coconut source)

                        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
                        if not (_coconut_match_args_len == 1):  #153 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((z, after_next))', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_args[0]  #153 (line in Coconut source)
                        if not (((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 2)):  #153 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((z, after_next))', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)
                        _coconut_match_set_name_z = _coconut_match_temp_8[0]  #153 (line in Coconut source)
                        _coconut_match_set_name_after_next = _coconut_match_temp_8[1]  #153 (line in Coconut source)
                        if _coconut_match_kwargs:  #153 (line in Coconut source)
                            raise _coconut_FunctionMatchError('def ((z, after_next))', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)
                        z = _coconut_match_set_name_z  #153 (line in Coconut source)
                        after_next = _coconut_match_set_name_after_next  #153 (line in Coconut source)
                        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #153 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((z, after_next))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #153 (line in Coconut source)
                        return (z, _composed(before_next, after_next))  #155 (line in Coconut source)

                return _coconut_lambda_5  #153 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(  #154 (line in Coconut source)
                    (((lambda _coconut_lambda_arg_0: ([((z, _composed(before_next, after_next))) for [z, after_next] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_5(_coconut.locals(), TYPE_CHECKING or  #155 (line in Coconut source)
                (lambda: (lambda: x, ))))),  #153 (line in Coconut source)
                    after.unMSF(y))  #156 (line in Coconut source)

        return _coconut_lambda_4  #153 (line in Coconut source)
    return MSF(lambda x: (bind)(before.unMSF(x), (_coconut_lambda_builder_4(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, ))))))  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_composed)  #152 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _mapped(  #161 (line in Coconut source)
    msf: MSF[T.Any, T.Any, T.Any],  #162 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #163 (line in Coconut source)
    ) -> MSF[T.Any, T.Any, T.Any]:  #164 (line in Coconut source)
    return _coconut_tail_call_of(msf.__fmap__)(func)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped)  #161 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def _as_operand(x: T.Any) -> MSF[T.Any, T.Any, T.Any]:  #168 (line in Coconut source)
    if (_coconut.isinstance)(x, MSF):  #169 (line in Coconut source)
        return x  #169 (line in Coconut source)
    return _coconut_tail_call_of(MSF.__pure__)(x)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_operand)  #168 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _both(  #172 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #173 (line in Coconut source)
    one: T.Any,  #174 (line in Coconut source)
    other: T.Any  #175 (line in Coconut source)
    ) -> MSF[T.Any, T.Any, T.Any]:  #176 (line in Coconut source)
    @_coconut_tco  #177 (line in Coconut source)
    def _coconut_where_go_1(left: MSF, right: MSF) -> MSF:  #177 (line in Coconut source)
        def _coconut_lambda_builder_6(_coconut_lambda_locals_6, _coconut_lambda_refs_6):  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                x = _coconut.typing.cast(_coconut.typing.Any, None)  #178 (line in Coconut source)
            else:  #178 (line in Coconut source)
                try: x = _coconut_lambda_locals_6['x'] if 'x' in _coconut_lambda_locals_6 else _coconut_lambda_refs_6()[0]()  #178 (line in Coconut source)
                except _coconut.NameError: pass  #178 (line in Coconut source)
            @_coconut_tco  #178 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #178 (line in Coconut source)
            def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)
                if TYPE_CHECKING:  #178 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #178 (line in Coconut source)
                    _coconut_match_set_name_left_next = _coconut.unmatched  #178 (line in Coconut source)
                    y = _coconut.unmatched  #178 (line in Coconut source)
                    left_next = _coconut.unmatched  #178 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #178 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #178 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, left_next))', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #178 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #178 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, left_next))', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_9[0]  #178 (line in Coconut source)
                _coconut_match_set_name_left_next = _coconut_match_temp_9[1]  #178 (line in Coconut source)
                if _coconut_match_kwargs:  #178 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, left_next))', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)
                y = _coconut_match_set_name_y  #178 (line in Coconut source)
                left_next = _coconut_match_set_name_left_next  #178 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #178 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, left_next))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)
                def _coconut_lambda_builder_7(_coconut_lambda_locals_7, _coconut_lambda_refs_7):  #178 (line in Coconut source)
                    if TYPE_CHECKING:  #178 (line in Coconut source)
                        x = _coconut.typing.cast(_coconut.typing.Any, None)  #178 (line in Coconut source)
                    else:  #178 (line in Coconut source)
                        try: x = _coconut_lambda_locals_7['x'] if 'x' in _coconut_lambda_locals_7 else _coconut_lambda_refs_7()[0]()  #178 (line in Coconut source)
                        except _coconut.NameError: pass  #178 (line in Coconut source)
                    if TYPE_CHECKING:  #178 (line in Coconut source)
                        _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([((func(y, z), _coconut_where_go_1(left_next, right_next))) for [z, right_next] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #181 (line in Coconut source)
                    else:  #178 (line in Coconut source)
                        @_coconut_match_params('1 _coconut_match_arg_0')  #178 (line in Coconut source)
                        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #178 (line in Coconut source)
                            if TYPE_CHECKING:  #178 (line in Coconut source)
                                _coconut_match_set_name_z = _coconut.unmatched  #178 (line in Coconut source)
                                _coconut_match_set_name_right_next = _coconut.unmatched  #178 (line in Coconut source)
                                z = _coconut.unmatched  #181 (line in Coconut source)
                                right_next = _coconut.unmatched  #181 (line in Coconut source)
                            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #181 (line in Coconut source)

                            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #178 (line in Coconut source)
                            if not (_coconut_match_args_len == 1):  #178 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((z, right_next))', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_args[0]  #178 (line in Coconut source)
                            if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #178 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((z, right_next))', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)
                            _coconut_match_set_name_z = _coconut_match_temp_10[0]  #178 (line in Coconut source)
                            _coconut_match_set_name_right_next = _coconut_match_temp_10[1]  #178 (line in Coconut source)
                            if _coconut_match_kwargs:  #178 (line in Coconut source)
                                raise _coconut_FunctionMatchError('def ((z, right_next))', _coconut_match_args, _coconut_match_kwargs)  #178 (line in Coconut source)
                            z = _coconut_match_set_name_z  #178 (line in Coconut source)
                            right_next = _coconut_match_set_name_right_next  #178 (line in Coconut source)
                            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #178 (line in Coconut source)
                                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((z, right_next))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)
                            return (func(y, z), _coconut_where_go_1(left_next, right_next))  #181 (line in Coconut source)

                    return _coconut_lambda_7  #178 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(  #180 (line in Coconut source)
                            (((lambda _coconut_lambda_arg_0: ([((func(y, z), _coconut_where_go_1(left_next, right_next))) for [z, right_next] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_7(_coconut.locals(), TYPE_CHECKING or  #181 (line in Coconut source)
                    (lambda: (lambda: x, ))))),  #179 (line in Coconut source)
                            right.unMSF(x))  #182 (line in Coconut source)

            return _coconut_lambda_6  #178 (line in Coconut source)
        return _coconut_tail_call_of(MSF)(  #178 (line in Coconut source)
            lambda x: (bind)(left.unMSF(x), (_coconut_lambda_builder_6(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, ))))))  #179 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_go_1, None, lambda: {"MSF": lambda: MSF})  #178 (line in Coconut source)


    return _coconut_tail_call_of(_coconut_where_go_1)(_as_operand(one), _as_operand(other))  #177 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #172 (line in Coconut source)


def morphGS(  #188 (line in Coconut source)
    morph: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any],  #189 (line in Coconut source)
    msf: AnyMSF[T.Any, T.Any, T.Any]  #190 (line in Coconut source)
    ) -> MSF[T.Any, T.Any, T.Any]:  #191 (line in Coconut source)
    """
    morphGS :: Monad m2 => (forall c . (a1 -> m1 (b1, c)) -> (a2 -> m2 (b2, c))) -> MSF m1 a1 b1 -> MSF m2 a2 b2
    -- changes its inputs, outputs, and monad. morph takes what the MSF does
    --  and the new input, and has to keep the second part of what that gives
    """  #196 (line in Coconut source)
    def _coconut_lambda_builder_8(_coconut_lambda_locals_8, _coconut_lambda_refs_8):  #197 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            x = _coconut.typing.cast(_coconut.typing.Any, None)  #197 (line in Coconut source)
        else:  #197 (line in Coconut source)
            try: x = _coconut_lambda_locals_8['x'] if 'x' in _coconut_lambda_locals_8 else _coconut_lambda_refs_8()[0]()  #197 (line in Coconut source)
            except _coconut.NameError: pass  #197 (line in Coconut source)
        if TYPE_CHECKING:  #197 (line in Coconut source)
            _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([((y, morphGS(morph, after))) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #198 (line in Coconut source)
        else:  #197 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #197 (line in Coconut source)
            def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)
                if TYPE_CHECKING:  #197 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #197 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut.unmatched  #197 (line in Coconut source)
                    y = _coconut.unmatched  #198 (line in Coconut source)
                    after = _coconut.unmatched  #198 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #197 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #197 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2)):  #197 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_11[0]  #197 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_11[1]  #197 (line in Coconut source)
                if _coconut_match_kwargs:  #197 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #197 (line in Coconut source)
                y = _coconut_match_set_name_y  #197 (line in Coconut source)
                after = _coconut_match_set_name_after  #197 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #197 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #197 (line in Coconut source)
                return (y, morphGS(morph, after))  #198 (line in Coconut source)

        return _coconut_lambda_8  #197 (line in Coconut source)
    return MSF(lambda x: fmap(  #197 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((y, morphGS(morph, after))) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_8(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, ))))), morph(asMSF(msf).unMSF, x)))  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(morphGS)  #188 (line in Coconut source)


_coconut_typevar_M_3 = _coconut.typing.TypeVar("_coconut_typevar_M_3", infer_variance=True)  #202 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #202 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #202 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #202 (line in Coconut source)

def feedback(start: _coconut_typevar_C_4, msf: AnyMSF[_coconut_typevar_M_3, (_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_C_4]), (_coconut.typing.Tuple[_coconut_typevar_B_4, _coconut_typevar_C_4])]) -> MSF[_coconut_typevar_M_3, _coconut_typevar_A_3, _coconut_typevar_B_4]:  #202 (line in Coconut source)
    """
    feedback :: Monad m => c -> MSF m (a, c) (b, c) -> MSF m a b
    -- gives the second part of each output back with the next input
    """  #206 (line in Coconut source)
    def _coconut_lambda_builder_9(_coconut_lambda_locals_9, _coconut_lambda_refs_9):  #207 (line in Coconut source)
        if TYPE_CHECKING:  #207 (line in Coconut source)
            x = _coconut.typing.cast(_coconut.typing.Any, None)  #207 (line in Coconut source)
        else:  #207 (line in Coconut source)
            try: x = _coconut_lambda_locals_9['x'] if 'x' in _coconut_lambda_locals_9 else _coconut_lambda_refs_9()[0]()  #207 (line in Coconut source)
            except _coconut.NameError: pass  #207 (line in Coconut source)
        if TYPE_CHECKING:  #207 (line in Coconut source)
            _coconut_lambda_9 = (lambda _coconut_lambda_arg_0: ([((y, feedback(c, after))) for [_coconut_lambda_arg_0_0, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [y, c] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0]))  #208 (line in Coconut source)
        else:  #207 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #207 (line in Coconut source)
            def _coconut_lambda_9(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #207 (line in Coconut source)
                if TYPE_CHECKING:  #207 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #207 (line in Coconut source)
                    _coconut_match_set_name_c = _coconut.unmatched  #207 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut.unmatched  #207 (line in Coconut source)
                    y = _coconut.unmatched  #208 (line in Coconut source)
                    c = _coconut.unmatched  #208 (line in Coconut source)
                    after = _coconut.unmatched  #208 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #207 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #207 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #207 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((y, c), after))', _coconut_match_args, _coconut_match_kwargs)  #207 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #207 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #207 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((y, c), after))', _coconut_match_args, _coconut_match_kwargs)  #207 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_temp_12[0]  #207 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_12[1]  #207 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2)):  #207 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((y, c), after))', _coconut_match_args, _coconut_match_kwargs)  #207 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_13[0]  #207 (line in Coconut source)
                _coconut_match_set_name_c = _coconut_match_temp_13[1]  #207 (line in Coconut source)
                if _coconut_match_kwargs:  #207 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (((y, c), after))', _coconut_match_args, _coconut_match_kwargs)  #207 (line in Coconut source)
                y = _coconut_match_set_name_y  #207 (line in Coconut source)
                c = _coconut_match_set_name_c  #207 (line in Coconut source)
                after = _coconut_match_set_name_after  #207 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #207 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (((y, c), after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #207 (line in Coconut source)
                return (y, feedback(c, after))  #208 (line in Coconut source)

        return _coconut_lambda_9  #207 (line in Coconut source)
    return MSF(lambda x: fmap(  #207 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((y, feedback(c, after))) for [_coconut_lambda_arg_0_0, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [y, c] in ((_coconut_lambda_arg_0_0,) if _coconut.isinstance(_coconut_lambda_arg_0_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_9(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, ))))), asMSF(msf).unMSF((x, start))))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feedback)  #202 (line in Coconut source)


_coconut_typevar_M_4 = _coconut.typing.TypeVar("_coconut_typevar_M_4", infer_variance=True)  #212 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #212 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #212 (line in Coconut source)

@_coconut_tco  #216 (line in Coconut source)
def embed(msf: AnyMSF[_coconut_typevar_M_4, _coconut_typevar_A_4, _coconut_typevar_B_5], xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> T.Any:  #212 (line in Coconut source)
    """
    embed :: Monad m => MSF m a b -> [a] -> m [b]
    -- its outputs for these inputs
    """  #216 (line in Coconut source)
    if TYPE_CHECKING:  #217 (line in Coconut source)
        _coconut_lambda_10 = (lambda _coconut_lambda_arg_0: ([(_unlinked(ys)) for [_msf, ys] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #217 (line in Coconut source)
    else:  #217 (line in Coconut source)
        @_coconut_tco  #217 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #217 (line in Coconut source)
        def _coconut_lambda_10(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #217 (line in Coconut source)
            if TYPE_CHECKING:  #217 (line in Coconut source)
                _coconut_match_set_name__msf = _coconut.unmatched  #217 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut.unmatched  #217 (line in Coconut source)
                _msf = _coconut.unmatched  #217 (line in Coconut source)
                ys = _coconut.unmatched  #217 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #217 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #217 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #217 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_msf, ys))', _coconut_match_args, _coconut_match_kwargs)  #217 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_args[0]  #217 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2)):  #217 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_msf, ys))', _coconut_match_args, _coconut_match_kwargs)  #217 (line in Coconut source)
            _coconut_match_set_name__msf = _coconut_match_temp_14[0]  #217 (line in Coconut source)
            _coconut_match_set_name_ys = _coconut_match_temp_14[1]  #217 (line in Coconut source)
            if _coconut_match_kwargs:  #217 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_msf, ys))', _coconut_match_args, _coconut_match_kwargs)  #217 (line in Coconut source)
            _msf = _coconut_match_set_name__msf  #217 (line in Coconut source)
            ys = _coconut_match_set_name_ys  #217 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #217 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_msf, ys))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #217 (line in Coconut source)
            return _coconut_tail_call_of(_unlinked)(ys)  #217 (line in Coconut source)

    return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([(_unlinked(ys)) for [_msf, ys] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_10)), foldM(_embed_one, (asMSF(msf), ()), xs))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(embed)  #212 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
@_coconut_match_params('1 _coconut_match_arg_0, x')  #220 (line in Coconut source)
def _embed_one(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  # pyright: ignore[reportRedeclaration]  #220 (line in Coconut source)
    if TYPE_CHECKING:  #220 (line in Coconut source)
        _coconut_match_set_name_msf = _coconut.unmatched  #220 (line in Coconut source)
        _coconut_match_set_name_ys = _coconut.unmatched  #220 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #220 (line in Coconut source)
        msf = _coconut.unmatched  #220 (line in Coconut source)
        ys = _coconut.unmatched  #220 (line in Coconut source)
        x = _coconut.unmatched  #220 (line in Coconut source)
    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
    if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs))):  #220 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _embed_one((msf, ys), x)', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)
    _coconut_match_temp_15 = _coconut_match_args[0]  #220 (line in Coconut source)
    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #220 (line in Coconut source)
    if not (((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2)):  #220 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _embed_one((msf, ys), x)', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)
    _coconut_match_set_name_msf = _coconut_match_temp_15[0]  #220 (line in Coconut source)
    _coconut_match_set_name_ys = _coconut_match_temp_15[1]  #220 (line in Coconut source)
    _coconut_match_set_name_x = _coconut_match_temp_16  #220 (line in Coconut source)
    if _coconut_match_kwargs:  #220 (line in Coconut source)
        raise _coconut_FunctionMatchError('def _embed_one((msf, ys), x)', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)
    msf = _coconut_match_set_name_msf  #220 (line in Coconut source)
    ys = _coconut_match_set_name_ys  #220 (line in Coconut source)
    x = _coconut_match_set_name_x  #220 (line in Coconut source)
    if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #220 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def _embed_one((msf, ys), x)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #220 (line in Coconut source)

    if TYPE_CHECKING:  #220 (line in Coconut source)
        _coconut_lambda_11 = (lambda _coconut_lambda_arg_0: ([((after, (y, ys))) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #220 (line in Coconut source)
    else:  #220 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #220 (line in Coconut source)
        def _coconut_lambda_11(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_match_set_name_y = _coconut.unmatched  #220 (line in Coconut source)
                _coconut_match_set_name_after = _coconut.unmatched  #220 (line in Coconut source)
                y = _coconut.unmatched  #220 (line in Coconut source)
                after = _coconut.unmatched  #220 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #220 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_args[0]  #220 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2)):  #220 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_match_temp_17[0]  #220 (line in Coconut source)
            _coconut_match_set_name_after = _coconut_match_temp_17[1]  #220 (line in Coconut source)
            if _coconut_match_kwargs:  #220 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)
            y = _coconut_match_set_name_y  #220 (line in Coconut source)
            after = _coconut_match_set_name_after  #220 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #220 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #220 (line in Coconut source)
            return (after, (y, ys))  #220 (line in Coconut source)

    return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([((after, (y, ys))) for [y, after] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_11)), msf.unMSF(x))  #220 (line in Coconut source)


if TYPE_CHECKING:  #220 (line in Coconut source)
    @_coconut_match_signature(_embed_one)  # type: ignore  #220 (line in Coconut source)
    def _embed_one(_coconut_match_arg_0: _coconut.typing.Any, /, x: _coconut.typing.Any): ...  #220 (line in Coconut source)


def _unlinked(ys: T.Any) -> T.List[T.Any]:  #223 (line in Coconut source)
    return [*unfold(lambda rest: rest or None, ys),][::-1]  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unlinked)  #223 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def reactimate(msf: AnyMSF[T.Any, Unit, Unit]) -> T.Any:  #227 (line in Coconut source)
    """
    reactimate :: Monad m => MSF m () () -> m ()
    -- runs it again and again
    """  #231 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #232 (line in Coconut source)
    def _coconut_lambda_12(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_match_set_name_after = _coconut.unmatched  #232 (line in Coconut source)
            after = _coconut.unmatched  #232 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #232 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, after))', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_args[0]  #232 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 2)):  #232 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, after))', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)
        _coconut_match_set_name_after = _coconut_match_temp_18[1]  #232 (line in Coconut source)
        if _coconut_match_kwargs:  #232 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((_, after))', _coconut_match_args, _coconut_match_kwargs)  #232 (line in Coconut source)
        after = _coconut_match_set_name_after  #232 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #232 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #232 (line in Coconut source)
        return _coconut_tail_call_of(reactimate)(after)  #232 (line in Coconut source)

    return _coconut_tail_call_of((bind))(asMSF(msf).unMSF(()), (_coconut_lambda_12))  #232 (line in Coconut source)


# proc:


# (an MSF for each await, by where it is, and in the order that they're reached there, for loops)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(reactimate)  #227 (line in Coconut source)


if TYPE_CHECKING:  #239 (line in Coconut source)
    _Steps = _coconut.TypeAliasType("_Steps", 'T.Mapping[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #239 (line in Coconut source)
else:  #239 (line in Coconut source)
    _Steps = _coconut_type_alias('_Steps', 'T.Mapping[T.Any, T.Any]', _coconut.globals())  #239 (line in Coconut source)



def _sampled(func: _coconut.typing.Callable[[T.Any], T.Any], steps: _Steps) -> MSF[T.Any, T.Any, T.Any]:  #242 (line in Coconut source)
    def _coconut_lambda_builder_10(_coconut_lambda_locals_10, _coconut_lambda_refs_10):  #243 (line in Coconut source)
        if TYPE_CHECKING:  #243 (line in Coconut source)
            x = _coconut.typing.cast(_coconut.typing.Any, None)  #243 (line in Coconut source)
        else:  #243 (line in Coconut source)
            try: x = _coconut_lambda_locals_10['x'] if 'x' in _coconut_lambda_locals_10 else _coconut_lambda_refs_10()[0]()  #243 (line in Coconut source)
            except _coconut.NameError: pass  #243 (line in Coconut source)
        if TYPE_CHECKING:  #243 (line in Coconut source)
            _coconut_lambda_13 = (  #245 (line in Coconut source)
                lambda _coconut_lambda_arg_0: ([((  #244 (line in Coconut source)
                    result, _sampled(func, _after_moment(steps, reached)))) for  #245 (line in Coconut source)
                [result, reached] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #244 (line in Coconut source)
        else:  #243 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #243 (line in Coconut source)
            def _coconut_lambda_13(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #243 (line in Coconut source)
                if TYPE_CHECKING:  #243 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut.unmatched  #243 (line in Coconut source)
                    _coconut_match_set_name_reached = _coconut.unmatched  #243 (line in Coconut source)
                    result = _coconut.unmatched  #243 (line in Coconut source)
                    reached = _coconut.unmatched  #243 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #243 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #243 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((result, reached))', _coconut_match_args, _coconut_match_kwargs)  #243 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #243 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 2)):  #243 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((result, reached))', _coconut_match_args, _coconut_match_kwargs)  #243 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_19[0]  #243 (line in Coconut source)
                _coconut_match_set_name_reached = _coconut_match_temp_19[1]  #243 (line in Coconut source)
                if _coconut_match_kwargs:  #243 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((result, reached))', _coconut_match_args, _coconut_match_kwargs)  #243 (line in Coconut source)
                result = _coconut_match_set_name_result  #243 (line in Coconut source)
                reached = _coconut_match_set_name_reached  #243 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #243 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((result, reached))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #243 (line in Coconut source)
                return (result, _sampled(func, _after_moment(steps, reached)))  #245 (line in Coconut source)

        return _coconut_lambda_13  #243 (line in Coconut source)
    return MSF(lambda x: fmap(  #243 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([((  #244 (line in Coconut source)
            result, _sampled(func, _after_moment(steps, reached)))) for  #245 (line in Coconut source)
        [result, reached] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_10(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: x, ))))),  #244 (line in Coconut source)
        _begin(_Block(lambda: func(x), ident), steps)))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sampled)  #242 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _begin(block: _Block, steps: _Steps) -> T.Any:  #251 (line in Coconut source)
    return _coconut_tail_call_of(_go_on)(block, (), *block.replay(()), steps, {})  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_begin)  #251 (line in Coconut source)


def _after_moment(steps: _Steps, reached: _Steps) -> _Steps:  #255 (line in Coconut source)
    """What wasn't reached stays as it was."""  #256 (line in Coconut source)
    return {**reached, **{  #257 (line in Coconut source)
        place: (*reached.get(place, ()), *_coconut_iter_getitem(old, _coconut.slice(len(reached.get(place, ())), None)))  #258 (line in Coconut source)
        for place, old in steps.items()}}  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_moment)  #255 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def _go_on(  #263 (line in Coconut source)
    block: _Block,  #264 (line in Coconut source)
    history: T.Tuple[T.Any, ...],  #265 (line in Coconut source)
    body: T.Any,  #266 (line in Coconut source)
    sent: (_coconut.typing.Tuple[bool, T.Any]),  #267 (line in Coconut source)
    steps: _Steps,  #268 (line in Coconut source)
    reached: _Steps  #269 (line in Coconut source)
    ) -> T.Any:  #270 (line in Coconut source)
    running, found = sent  #271 (line in Coconut source)
    if not running:  #272 (line in Coconut source)
        return _coconut_tail_call_of(pure)((found, reached))  #273 (line in Coconut source)
    if (_coconut.isinstance)(found, MatchError):  #274 (line in Coconut source)
        raise found  #275 (line in Coconut source)
    if not (_coconut.isinstance)(found, _Applied):  #276 (line in Coconut source)
        raise TypeError(  #277 (line in Coconut source)
            f"only MSFs that are given their input can be awaited in a proc, not {found!r}")  #278 (line in Coconut source)
    place = tuple(_awaiting(body))  #280 (line in Coconut source)
    before = reached.get(place, ())  #281 (line in Coconut source)
    olds = steps.get(place, ())  #282 (line in Coconut source)
    msf = olds[len(before)] if len(before) < len(olds) else asMSF(found.msf)  #283 (line in Coconut source)
    resumed = [False,]  #284 (line in Coconut source)
    @_coconut_tco  #285 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #285 (line in Coconut source)
    def _coconut_lambda_14(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #285 (line in Coconut source)
        if TYPE_CHECKING:  #285 (line in Coconut source)
            _coconut_match_set_name_y = _coconut.unmatched  #285 (line in Coconut source)
            _coconut_match_set_name_after = _coconut.unmatched  #285 (line in Coconut source)
            y = _coconut.unmatched  #285 (line in Coconut source)
            after = _coconut.unmatched  #285 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #285 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #285 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #285 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #285 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_match_args[0]  #285 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_20, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_20) == 2)):  #285 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #285 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_match_temp_20[0]  #285 (line in Coconut source)
        _coconut_match_set_name_after = _coconut_match_temp_20[1]  #285 (line in Coconut source)
        if _coconut_match_kwargs:  #285 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((y, after))', _coconut_match_args, _coconut_match_kwargs)  #285 (line in Coconut source)
        y = _coconut_match_set_name_y  #285 (line in Coconut source)
        after = _coconut_match_set_name_after  #285 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #285 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((y, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #285 (line in Coconut source)
        return _coconut_tail_call_of(_resume)(  #285 (line in Coconut source)
            block, (y, history), body, resumed, steps, {**reached, place: (*before, after)})  #286 (line in Coconut source)

    return _coconut_tail_call_of((bind))(msf.unMSF(found.x), (_coconut_lambda_14))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go_on)  #263 (line in Coconut source)


@_coconut_tco  #290 (line in Coconut source)
def _resume(  #290 (line in Coconut source)
    block: _Block,  #291 (line in Coconut source)
    history: T.Tuple[T.Any, ...],  #292 (line in Coconut source)
    body: T.Any,  #293 (line in Coconut source)
    resumed: T.List[bool],  #294 (line in Coconut source)
    steps: _Steps,  #295 (line in Coconut source)
    reached: _Steps  #296 (line in Coconut source)
    ) -> T.Any:  #297 (line in Coconut source)
    """If the monad goes on from the same place again, it's in a new copy of the body."""  #298 (line in Coconut source)
    if not resumed[0]:  #299 (line in Coconut source)
        resumed[0] = True  # NOQA (tracking whether body has been resumed yet)  #300 (line in Coconut source)
        return _coconut_tail_call_of(_go_on)(block, history, body, _advance(body, history[0]), steps, reached)  #301 (line in Coconut source)
    return _coconut_tail_call_of(_go_on)(block, history, *block.replay(history), steps, reached)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resume)  #290 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def _awaiting(body: T.Any) -> _coconut.typing.Iterable[int]:  #305 (line in Coconut source)
    """Where a coroutine is, and then where the one that it's awaiting is, and so on."""  #306 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(  #307 (line in Coconut source)
        lambda c: (c.cr_frame.f_lasti, c.cr_await) if (hasattr)(c, "cr_await") else None, body)  #308 (line in Coconut source)


#: proc :: (a -> ...) -> MSF m a b
#: -- MSF.proc: arrow notation, from an async function
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_awaiting)  #305 (line in Coconut source)


proc = MSF.proc  #314 (line in Coconut source)


__all__ = [  #317 (line in Coconut source)
    "MSF",  #318 (line in Coconut source)
    "AnyMSF",  #319 (line in Coconut source)
    "asMSF",  #320 (line in Coconut source)
    "morphGS",  #321 (line in Coconut source)
    "feedback",  #322 (line in Coconut source)
    "embed",  #323 (line in Coconut source)
    "reactimate",  #324 (line in Coconut source)
    "proc"]  #325 (line in Coconut source)
