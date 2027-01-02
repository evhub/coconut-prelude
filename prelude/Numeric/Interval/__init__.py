#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbf6f7b61

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Numeric/Interval/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Numeric.Interval (the intervals package): arithmetic with intervals, which
finds everything that a calculation can give when its inputs aren't known
exactly.

    from prelude.Numeric.Interval import through, operator +/-, operator <!
    length = 10 +/- 0.5
    length * (3 `through` 4)        # 28.5 ... 42.0
    1 / (0 `through` 4)             # 0.25 ... inf
    (1 `through` 2) <! (3 `through` 4)    # True

through is Haskell's ... operator (which is something else in Python), and
its interval is Empty if its first number is greater than its second. exp, sin, and the
other functions of Floating work on intervals, and so do ints and Fractions, for exact
results; with floats, ends aren't rounded outwards, as in Haskell.

An interval that's used twice counts as two unknown numbers: x - x isn't 0. In
Numeric.Interval.NonEmpty no interval is empty.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #21 (line in Coconut source)

import prelude.Numeric.Interval.Internal as _Internal  #23 (line in Coconut source)
from prelude.base.deriving import deriving  #24 (line in Coconut source)
from prelude.base.deriving import Ord  #24 (line in Coconut source)
from prelude.base.show import showParen  #25 (line in Coconut source)
from prelude.base.show import showsPrec  #25 (line in Coconut source)
from prelude.base.show import showString  #25 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import Maybe  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Numeric.Interval.Internal")  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Numeric.Interval.Internal import *  # NOQA (re-exported)  #27 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #27 (line in Coconut source)
from prelude.Numeric.Interval.Internal import Enclosure  #28 (line in Coconut source)
from prelude.Numeric.Interval.Internal import inf  #28 (line in Coconut source)
from prelude.Numeric.Interval.Internal import inf_  #28 (line in Coconut source)
from prelude.Numeric.Interval.Internal import null  #28 (line in Coconut source)
from prelude.Numeric.Interval.Internal import sup  #28 (line in Coconut source)
from prelude.Numeric.Interval.Internal import _coconut_op_U2f_U3d_U21  #28 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #62 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Interval: 'Interval[_coconut.typing.Any]'  #42 (line in Coconut source)
@deriving(Ord)  #41 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Interval'))  #42 (line in Coconut source)
class _coconut_union_Interval(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #42 (line in Coconut source)
    """
    data Interval a = I a a | Empty
    -- the numbers between two others, which are also in it. <> is hull
    """  #46 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    if TYPE_CHECKING:  #42 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Interval[_coconut.typing.Any]], ...]]'  #42 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Interval[_coconut.typing.Any]]]'  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        _coconut_union_variants = ('I', 'Empty')  #42 (line in Coconut source)

    def _ends(self: _coconut.typing.Union[I[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0]]) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]:  # type: ignore  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
        return tuple(T.cast(T.Any, self)) or None  # type: ignore  #51 (line in Coconut source)


    @_coconut_tco  #53 (line in Coconut source)
    def _between(self: _coconut.typing.Union[I[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0]], low: T.Any, high: T.Any) -> Interval[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #53 (line in Coconut source)
        return _coconut_tail_call_of((through))(low, high)  #57 (line in Coconut source)


    def _nothing(self: _coconut.typing.Union[I[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0]], exc: Exception) -> Interval[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
        return empty  #59 (line in Coconut source)

    def _nearest(self: _coconut.typing.Union[I[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0]], x: T.Any) -> Interval[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #60 (line in Coconut source)
        return empty  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[I[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0]], other: Interval[_coconut_typevar_B_0]) -> Interval[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  # pyright: ignore[reportGeneralTypeIssues]  #62 (line in Coconut source)
        return _coconut_tail_call_of(_Internal.hull)(  #62 (line in Coconut source)
            self, other)  #63 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    def __mempty__() -> Interval[T.Any]:  #67 (line in Coconut source)
        return empty  #67 (line in Coconut source)


    if TYPE_CHECKING:  #69 (line in Coconut source)
        @_coconut_tco  #69 (line in Coconut source)
        def __showsPrec__(self: _coconut.typing.Union[I[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0]], d: int) -> _coconut.typing.Callable[[str], str]:  # pyright: ignore[reportGeneralTypeIssues]  #69 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #69 (line in Coconut source)
                if _coconut.isinstance(self, Empty) or _coconut.isinstance(self, I):  #69 (line in Coconut source)
                    pass  #69 (line in Coconut source)
                else:  #69 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #69 (line in Coconut source)
            if _coconut.isinstance(self, Empty):  #71 (line in Coconut source)
                return showString("Empty")  #71 (line in Coconut source)
            if _coconut.isinstance(self, I):  #72 (line in Coconut source)
                low = self.low  #72 (line in Coconut source)
                high = self.high  #72 (line in Coconut source)
                return showParen(  #72 (line in Coconut source)
                    d > 3, _coconut_base_compose(showsPrec(3, high), (showString(" ... "), 0, False), (showsPrec(3, low), 0, False)))  #73 (line in Coconut source)


            # empty :: Interval a
            raise _coconut.NotImplementedError  #69 (line in Coconut source)
    else:  #69 (line in Coconut source)
        @_coconut_tco  #69 (line in Coconut source)
        @_coconut_match_params('1 self, d', {"d": 'int', "return": '_coconut.typing.Callable[[str], str]'}, classdict=_coconut.locals())  #69 (line in Coconut source)
        def __showsPrec__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #69 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #69 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #69 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
            if not _coconut_match_check_0:  #71 (line in Coconut source)
                if _coconut_match_args_len == 2:  #71 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #71 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Empty if TYPE_CHECKING or _coconut_type(Empty) is _coconut_type else _coconut_checkable(Empty)):  #71 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, Empty, 'Empty', 0)  #71 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #71 (line in Coconut source)
                            if not _coconut_match_kwargs:  #71 (line in Coconut source)
                                _coconut_match_check_0 = True  #71 (line in Coconut source)
                if _coconut_match_check_0:  #71 (line in Coconut source)

                    return _coconut_tail_call_of(showString)("Empty")  #71 (line in Coconut source)

            if not _coconut_match_check_0:  #72 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("d" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #72 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("d")  #72 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, I if TYPE_CHECKING or _coconut_type(I) is _coconut_type else _coconut_checkable(I)):  #72 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_2, I, 'I', 2)  #72 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_3  #72 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #72 (line in Coconut source)
                            _coconut_match_set_name_low = _coconut_match_temp_4[0]  #72 (line in Coconut source)
                            _coconut_match_set_name_high = _coconut_match_temp_4[1]  #72 (line in Coconut source)
                            if not _coconut_match_kwargs:  #72 (line in Coconut source)
                                _coconut_match_check_0 = True  #72 (line in Coconut source)
                if _coconut_match_check_0:  #72 (line in Coconut source)
                    low = _coconut_match_set_name_low  #72 (line in Coconut source)
                    high = _coconut_match_set_name_high  #72 (line in Coconut source)
                    d = _coconut_match_set_name_d  #72 (line in Coconut source)

                    return _coconut_tail_call_of(showParen)(  #72 (line in Coconut source)
                        d > 3, _coconut_base_compose(showsPrec(3, high), (showString(" ... "), 0, False), (showsPrec(3, low), 0, False)))  #73 (line in Coconut source)




            if _coconut_match_check_0 is False:  #69 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __showsPrec__', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #42 (line in Coconut source)
if TYPE_CHECKING:  #47 (line in Coconut source)
    class _coconut_data_fields_I(_coconut.typing.Tuple['_coconut_typevar_A_0', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #47 (line in Coconut source)
        __match_args__ = ('low', 'high')  #47 (line in Coconut source)
        def __new__(cls, low: '_coconut_typevar_A_0', high: '_coconut_typevar_A_0'):  #47 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def low(self) -> '_coconut_typevar_A_0':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def high(self) -> '_coconut_typevar_A_0':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    class _coconut_data_fields_I(_coconut.NamedTuple("I", [("low", '_coconut_typevar_A_0'), ("high", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #47 (line in Coconut source)
        __slots__ = ()  #47 (line in Coconut source)
class I(_coconut_union_Interval[_coconut_typevar_A_0], _coconut_data_fields_I[_coconut_typevar_A_0], Enclosure, _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('low', 'high')  #47 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        low: _coconut_typevar_A_0  #47 (line in Coconut source)
        high: _coconut_typevar_A_0  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (low, high,) = _coconut.data_field_getters(2)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #47 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #47 (line in Coconut source)
        __iter_getitem__ = None  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('low', 'high'))  #47 (line in Coconut source)
class Empty(_coconut_union_Interval[_coconut_typevar_A_0], _coconut.collections.namedtuple("Empty", ()), Enclosure, _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #48 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #48 (line in Coconut source)
        __iter_getitem__ = None  #48 (line in Coconut source)


if TYPE_CHECKING:  #42 (line in Coconut source)
    Interval: _coconut.typing.TypeAlias = _coconut.typing.Union[I[_coconut_typevar_A_0], Empty[_coconut_typevar_A_0]]  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    _coconut_union_Interval.__union_variants__ = (I, Empty)  #42 (line in Coconut source)
    _coconut_union_Interval.__union__ = _coconut_union_Interval  #42 (line in Coconut source)
    Interval = _coconut_union_Interval  #42 (line in Coconut source)

empty: Interval[T.Any] = Empty()  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #81 (line in Coconut source)

def through(low: _coconut_typevar_A_1, high: _coconut_typevar_A_1) -> Interval[_coconut_typevar_A_1]:  #81 (line in Coconut source)
    """
    (...) :: Ord a => a -> a -> Interval a
    """  #84 (line in Coconut source)
    return I(low, high) if T.cast(T.Any, low) <= high else empty  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(through)  #81 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def interval(low: _coconut_typevar_A_2, high: _coconut_typevar_A_2) -> Maybe[Interval[_coconut_typevar_A_2]]:  #88 (line in Coconut source)
    """
    interval :: Ord a => a -> a -> Maybe (Interval a)
    """  #91 (line in Coconut source)
    if T.cast(T.Any, low) <= high:  #92 (line in Coconut source)
        return _coconut_tail_call_of(Just)(I(low, high))  #92 (line in Coconut source)
    return nothing  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interval)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def plusMinus(x: T.Any, y: T.Any) -> Interval[T.Any]:  #95 (line in Coconut source)
    """
    (+/-) :: (Num a, Ord a) => a -> a -> Interval a
    -- the numbers at most y away from x
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of((through))((x - y), (x + y))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(plusMinus)  #95 (line in Coconut source)


_coconut_op_U2b_U2f_U2d = plusMinus  #103 (line in Coconut source)

# whole :: Fractional a => Interval a
whole: Interval[float] = I(-inf_, inf_)  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #109 (line in Coconut source)

def singleton(x: _coconut_typevar_A_3) -> Interval[_coconut_typevar_A_3]:  #109 (line in Coconut source)
    """
    singleton :: a -> Interval a
    """  #112 (line in Coconut source)
    return I(x, x)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #109 (line in Coconut source)


def symmetric(x: T.Any) -> Interval[T.Any]:  #116 (line in Coconut source)
    """
    symmetric :: (Num a, Ord a) => a -> Interval a
    -- from -x to x, or from x to -x
    """  #120 (line in Coconut source)
    return I(-abs(x), abs(x))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmetric)  #116 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #124 (line in Coconut source)

def intersection(x: Interval[_coconut_typevar_A_4], y: Interval[_coconut_typevar_A_4]) -> Interval[_coconut_typevar_A_4]:  #124 (line in Coconut source)
    """
    intersection :: Ord a => Interval a -> Interval a -> Interval a
    """  #127 (line in Coconut source)
    return (  #128 (line in Coconut source)
        empty  #129 (line in Coconut source)
        if null(x) or null(y) or (_coconut_op_U2f_U3d_U21)(x, y)  #130 (line in Coconut source)
        else I(max(inf(x), inf(y)), min(sup(x), sup(y))))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #124 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def deflate(n: T.Any, x: Interval[T.Any]) -> Interval[T.Any]:  #135 (line in Coconut source)
    """
    deflate :: (Num a, Ord a) => a -> Interval a -> Interval a
    -- with n taken away at both ends
    """  #139 (line in Coconut source)
    if null(x):  #140 (line in Coconut source)
        return empty  #140 (line in Coconut source)
    return _coconut_tail_call_of((through))((inf(x) + n), (sup(x) - n))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deflate)  #135 (line in Coconut source)


__all__ = ["_coconut_op_U2b_U2f_U2d",  #143 (line in Coconut source)
    "Interval",  #145 (line in Coconut source)
    "I",  #146 (line in Coconut source)
    "Empty",  #147 (line in Coconut source)
    "empty",  #148 (line in Coconut source)
    "through",  #149 (line in Coconut source)
    "interval",  #150 (line in Coconut source)
    "plusMinus",  #151 (line in Coconut source)
    "whole",  #152 (line in Coconut source)
    "singleton",  #153 (line in Coconut source)
    "symmetric",  #154 (line in Coconut source)
    "intersection",  #155 (line in Coconut source)
    "deflate"]  #156 (line in Coconut source)
__all__.extend(_Internal.__all__)  # NOQA (re-exported; pyright reads this form)  #158 (line in Coconut source)
