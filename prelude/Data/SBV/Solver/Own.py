#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6296cf6d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/SBV/Solver/Own.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Solver.Own: an SMT solver of the prelude's own, so that nothing has to be installed. It
knows conditions, words, whole and real numbers, characters, tuples, data types
without recursion, arrays, functions that aren't known, and quantifiers; numbers that are
multiplied with each other are hard, and there may be no answer about them. Solvers written in
C++ are much faster.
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

if TYPE_CHECKING:
    _coconut_recursive_func_0 = None  # type: _coconut.typing.Any
    _coconut_recursive_func_1 = None  # type: _coconut.typing.Any


if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)
from fractions import Fraction  #10 (line in Coconut source)

from prelude.Data.SBV.Core.Data import ArrayModel  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import FALSE  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import literalOf  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import sameAs  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBV  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import choose  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import TRUE  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import substituted  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Data import variablesOf  #12 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import constructors  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KADT  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KArray  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBool  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBounded  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KChar  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import Kind  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KList  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KSet  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KString  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KTuple  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KUnbounded  #15 (line in Coconut source)
from prelude.Data.SBV.Solver.Encode import Encoder  #29 (line in Coconut source)
from prelude.Data.SBV.Solver.Encode import Parts  #29 (line in Coconut source)
from prelude.Data.SBV.Solver.Encode import Quantified  #29 (line in Coconut source)
from prelude.Data.SBV.Solver.Encode import Sum  #29 (line in Coconut source)
from prelude.Data.SBV.Solver.Search import Undecided  #30 (line in Coconut source)
from prelude.Data.SBV.Solver.Simplex import near  #31 (line in Coconut source)
from prelude.Data.SBV.Solver.Simplex import Near  #31 (line in Coconut source)


class Model(_coconut.NamedTuple("Model", [("values", 'T.Mapping[SBV[T.Any], T.Any]'), ("functions", 'T.Mapping[T.Any, ArrayModel]')])):  #34 (line in Coconut source)
    """What variables are in a solution, and functions, whose arguments are tuples."""  #38 (line in Coconut source)

    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('values', 'functions')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        values: T.Mapping[SBV[T.Any], T.Any]  #34 (line in Coconut source)
        functions: T.Mapping[T.Any, ArrayModel]  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (values, functions,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    @_coconut_tco  #40 (line in Coconut source)
    def evaluated(self, xs: _coconut.typing.Sequence[SBV[T.Any]]) -> T.List[SBV[T.Any]]:  #40 (line in Coconut source)
        """What some values are in this solution."""  #41 (line in Coconut source)
        return _coconut_tail_call_of(substituted)({  #42 (line in Coconut source)
                x: literalOf(  #44 (line in Coconut source)
                    x.kind, self.values[x] if x in self.values else zeroOf(x.kind))  #45 (line in Coconut source)
                for x in variablesOf(xs)},  #47 (line in Coconut source)
            xs,  #49 (line in Coconut source)
            self.applied)  #50 (line in Coconut source)


    def value(self, x: SBV[T.Any]) -> T.Any:  #53 (line in Coconut source)
        """What a value is in this solution."""  #54 (line in Coconut source)
        found = self.evaluated([x,])[0]  #55 (line in Coconut source)
        if found.op != "literal":  #56 (line in Coconut source)
            raise Undecided(f"what this is can't be worked out: {found.op}")  #57 (line in Coconut source)
        return found.info  #58 (line in Coconut source)


    def applied(self, info: T.Any, args: T.Tuple[SBV[T.Any], ...]) -> SBV[T.Any]:  #60 (line in Coconut source)
        """What a function gives for some arguments, which may not all be known."""  #61 (line in Coconut source)
        _coconut_where_table_0 = (ArrayModel((), zeroOf(info[2])) if (__coconut_none_coalesce_0__ := self.functions.get(info)) is None else __coconut_none_coalesce_0__)  #75 (line in Coconut source)


        return reduce(  #62 (line in Coconut source)
            lambda rest, pair: choose(  #63 (line in Coconut source)
                reduce(  #64 (line in Coconut source)
                    (_coconut.operator.and_),  #65 (line in Coconut source)
                    [sameAs(x, literalOf(x.kind, y)) for x, y in zip(args, pair[0])],  #66 (line in Coconut source)
                    TRUE),  #67 (line in Coconut source)
                literalOf(info[2], pair[1]),  #69 (line in Coconut source)
                rest),  #70 (line in Coconut source)
            _coconut_where_table_0.assocs[::-1],  #72 (line in Coconut source)
            literalOf(info[2], _coconut_where_table_0.default))  #73 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('values', 'functions'))  #75 (line in Coconut source)

if TYPE_CHECKING:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def zeroOf(kind: Kind) -> T.Any:  #78 (line in Coconut source)
        """A value of a kind, for what could be anything."""  #78 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, KBool, 'KBool', 0)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, KChar, 'KChar', 0)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, KString, 'KString', 0)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, KList, 'KList', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, KSet, 'KSet', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, KTuple, 'KTuple', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, KArray, 'KArray', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(KBool, _coconut.typing.cast(KBool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #81 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_0):  #81 (line in Coconut source)
            return False  #81 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(KChar, _coconut.typing.cast(KChar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #82 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_1):  #82 (line in Coconut source)
            return "A"  #82 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(KString, _coconut.typing.cast(KString, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #83 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_2):  #83 (line in Coconut source)
            return ""  #83 (line in Coconut source)
        if _coconut.isinstance(kind, KList):  #84 (line in Coconut source)
            return ()  #84 (line in Coconut source)
        if _coconut.isinstance(kind, KSet):  #85 (line in Coconut source)
            return frozenset()  #85 (line in Coconut source)
        if _coconut.isinstance(kind, KTuple):  #86 (line in Coconut source)
            parts = _coconut.data_fields_tuple(_coconut.fields_of(KTuple)(kind))[0]  #86 (line in Coconut source)
            return tuple(map(zeroOf, parts))  #86 (line in Coconut source)
        if _coconut.isinstance(kind, KArray):  #87 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(KArray)(kind))[1]  #87 (line in Coconut source)
            return ArrayModel((), zeroOf(value))  #87 (line in Coconut source)
        if _coconut.isinstance(kind, KADT):  #88 (line in Coconut source)
            _coconut_case_kind_0 = kind  #88 (line in Coconut source)
            _coconut_where_con_0 = min(constructors(_coconut_case_kind_0), key=(lambda found: len(found.fields)))  #91 (line in Coconut source)
            return (_coconut_where_con_0.make(*(zeroOf(field) for _, field in _coconut_where_con_0.fields)) if _coconut_where_con_0.fields else _coconut_where_con_0.make)  #89 (line in Coconut source)

        return 0  #92 (line in Coconut source)


else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('0 kind', {"kind": 'Kind', "return": 'T.Any'})  #78 (line in Coconut source)
    def zeroOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """A value of a kind, for what could be anything."""  #78 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #78 (line in Coconut source)
        if not _coconut_match_check_0:  #81 (line in Coconut source)
            if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, KBool if TYPE_CHECKING or _coconut_type(KBool) is _coconut_type else _coconut_checkable(KBool)):  #81 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, KBool, 'KBool', 0)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_0 = True  #81 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #81 (line in Coconut source)
                        _coconut_match_check_0 = None  #81 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, KBool, 'KBool', 0, ())  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)

                return False  #81 (line in Coconut source)

        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar)):  #82 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, KChar, 'KChar', 0)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_0 = True  #82 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #82 (line in Coconut source)
                        _coconut_match_check_0 = None  #82 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, KChar, 'KChar', 0, ())  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)

                return "A"  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, KString if TYPE_CHECKING or _coconut_type(KString) is _coconut_type else _coconut_checkable(KString)):  #83 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, KString, 'KString', 0)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_0 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #83 (line in Coconut source)
                        _coconut_match_check_0 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, KString, 'KString', 0, ())  #83 (line in Coconut source)
            if _coconut_match_check_0:  #83 (line in Coconut source)

                return ""  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, KList if TYPE_CHECKING or _coconut_type(KList) is _coconut_type else _coconut_checkable(KList)):  #84 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, KList, 'KList', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #84 (line in Coconut source)
                        _coconut_match_check_0 = None  #84 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, KList, 'KList', 1, ())  #84 (line in Coconut source)
            if _coconut_match_check_0:  #84 (line in Coconut source)

                return ()  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #85 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, KSet if TYPE_CHECKING or _coconut_type(KSet) is _coconut_type else _coconut_checkable(KSet)):  #85 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, KSet, 'KSet', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #85 (line in Coconut source)
                        _coconut_match_check_0 = None  #85 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, KSet, 'KSet', 1, ())  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)

                return frozenset()  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, KTuple if TYPE_CHECKING or _coconut_type(KTuple) is _coconut_type else _coconut_checkable(KTuple)):  #86 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, KTuple, 'KTuple', 1)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #86 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_11[0]  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #86 (line in Coconut source)
                        _coconut_match_check_0 = None  #86 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, KTuple, 'KTuple', 1, ())  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #86 (line in Coconut source)

                return tuple(map(zeroOf, parts))  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, KArray if TYPE_CHECKING or _coconut_type(KArray) is _coconut_type else _coconut_checkable(KArray)):  #87 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, KArray, 'KArray', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_13[1]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #87 (line in Coconut source)
                        _coconut_match_check_0 = None  #87 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, KArray, 'KArray', 2, ())  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                value = _coconut_match_set_name_value  #87 (line in Coconut source)

                return _coconut_tail_call_of(ArrayModel)((), zeroOf(value))  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, KADT if TYPE_CHECKING or _coconut_type(KADT) is _coconut_type else _coconut_checkable(KADT)):  #88 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_14  #88 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_0 = True  #88 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #88 (line in Coconut source)
                        _coconut_match_check_0 = None  #88 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, KADT, 'KADT', 3, ())  #88 (line in Coconut source)
            if _coconut_match_check_0:  #88 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #88 (line in Coconut source)

                _coconut_where_con_0 = min(constructors(kind), key=(lambda found: len(found.fields)))  #91 (line in Coconut source)
                if _coconut_where_con_0.fields:  #89 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_where_con_0.make)(*(zeroOf(field) for _, field in _coconut_where_con_0.fields))  #89 (line in Coconut source)
                return _coconut_where_con_0.make  #89 (line in Coconut source)


        if not _coconut_match_check_0:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 1:  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)

                return 0  #92 (line in Coconut source)



        if not _coconut_match_check_0:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def zeroOf', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #78 (line in Coconut source)




class Optimum(_coconut.NamedTuple("Optimum", [("value", 'T.Any'), ("infinite", 'int'), ("beside", 'T.Any')])):  #95 (line in Coconut source)
    """
    The best that something can be: a value, or 1 or -1 times infinity; and if it's only
    possible to get as close as wanted to it, how many times something that's smaller than any
    number has to be added.
    """  #100 (line in Coconut source)


    __slots__ = ()  #95 (line in Coconut source)
    _coconut_is_data = True  #95 (line in Coconut source)
    __match_args__ = ('value', 'infinite', 'beside')  #95 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #95 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #95 (line in Coconut source)
    def __eq__(self, other):  #95 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #95 (line in Coconut source)
    def __hash__(self):  #95 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #95 (line in Coconut source)
    if not TYPE_CHECKING:  #95 (line in Coconut source)
        value: T.Any  #95 (line in Coconut source)
        infinite: int  #95 (line in Coconut source)
        beside: T.Any  #95 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #95 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #95 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #95 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #95 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #95 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, infinite, beside,) = _coconut.data_field_getters(3)  #95 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'infinite', 'beside'))  #95 (line in Coconut source)

class OwnSolver():  #103 (line in Coconut source)
    """A solver, which constraints can be added to and taken back from."""  #104 (line in Coconut source)

    def __init__(self, width: _coconut.typing.Optional[int]=None, effort: int=60):  #106 (line in Coconut source)
        self.encoder = Encoder(width)  # NOQA (initialization)  #107 (line in Coconut source)
        self.width = width  # NOQA (initialization)  #108 (line in Coconut source)
        self.effort = effort  # NOQA (initialization)  #109 (line in Coconut source)
        self.frames: T.List[int] = []  # NOQA (initialization)  #110 (line in Coconut source)
        self.asserted: T.List[T.List[SBV[bool]]] = [[],]  # NOQA (initialization)  #111 (line in Coconut source)
        self.found: _coconut.typing.Optional[Model] = None  # NOQA (initialization)  #112 (line in Coconut source)
        self.blamed: T.List[SBV[bool]] = []  # NOQA (initialization)  #113 (line in Coconut source)
        #: what kept it from deciding
        self.reason = ""  # NOQA (initialization)  #115 (line in Coconut source)
        self.why = ""  # NOQA (initialization)  #116 (line in Coconut source)


    def constrain(self, x: SBV[bool]) -> None:  #118 (line in Coconut source)
        """Add something that has to be true."""  #119 (line in Coconut source)
        self.asserted[-1].append(x)  # NOQA (a solver's state)  #120 (line in Coconut source)
        try:  #121 (line in Coconut source)
            self.encoder.search.clause(  #122 (line in Coconut source)
                [*(-y for y in self.frames[-1:]), self.encoder.encode(x)])  #123 (line in Coconut source)
        except Undecided as exc:  #125 (line in Coconut source)
            self.reason = str(exc)  # NOQA (a solver's state)  #126 (line in Coconut source)


    def push(self) -> None:  #128 (line in Coconut source)
        """Start a level, whose constraints can be taken back together."""  #129 (line in Coconut source)
        new = self.encoder.search.literal()  #130 (line in Coconut source)
        self.frames.append(new)  # NOQA (a solver's state)  #131 (line in Coconut source)
        self.asserted.append([])  # NOQA (a solver's state)  #132 (line in Coconut source)


    def pop(self) -> None:  #134 (line in Coconut source)
        self.encoder.search.clause([-self.frames.pop(),])  # NOQA (a solver's state)  #135 (line in Coconut source)
        self.asserted.pop()  # NOQA (a solver's state)  #136 (line in Coconut source)


    def check(self, assumed: _coconut.typing.Sequence[SBV[bool]]=()) -> str:  #138 (line in Coconut source)
        """Whether there's a solution: "sat", "unsat", or "unknown"."""  #139 (line in Coconut source)
        self.found = None  # NOQA (a solver's state)  #140 (line in Coconut source)
        self.why = ""  # NOQA (a solver's state)  #141 (line in Coconut source)
        if self.reason:  #142 (line in Coconut source)
            return "unknown"  #143 (line in Coconut source)
        try:  #144 (line in Coconut source)
            return "sat" if self.solve(list(assumed)) else "unsat"  #145 (line in Coconut source)
        except Undecided as exc:  #146 (line in Coconut source)
            # (only for this time, since there may be an answer with other assumptions)
            self.why = str(exc)  # NOQA (a solver's state)  #148 (line in Coconut source)
            return "unknown"  #149 (line in Coconut source)


    def reasonUnknown(self) -> str:  #151 (line in Coconut source)
        return self.reason or self.why  #151 (line in Coconut source)


    def solve(self, assumed: T.List[SBV[bool]]) -> bool:  #153 (line in Coconut source)
        literals = [self.encoder.encode(x) for x in assumed]  #154 (line in Coconut source)
        wanted = [x for level in self.asserted for x in level] + assumed  #155 (line in Coconut source)
        rounds = iter(range(self.effort))  #156 (line in Coconut source)
        result: T.List[bool] = []  #157 (line in Coconut source)
        while not result:  #158 (line in Coconut source)
            result.extend(self.attempt(next(rounds, None), assumed, literals, wanted))  # NOQA (only used here)  #159 (line in Coconut source)
        return result[0]  #160 (line in Coconut source)


    def attempt(  #162 (line in Coconut source)
        self,  #163 (line in Coconut source)
        number: _coconut.typing.Optional[int],  #164 (line in Coconut source)
        assumed: T.List[SBV[bool]],  #165 (line in Coconut source)
        literals: T.List[int],  #166 (line in Coconut source)
        wanted: T.List[SBV[bool]],  #167 (line in Coconut source)
        approximate: bool=True  #168 (line in Coconut source)
        ) -> T.List[bool]:  #169 (line in Coconut source)
        """
        Search for a solution and check it, which ends with an answer, or has taught the solver more.
        Any solution with only a few bits will do, if it may be approximate.
        """  #173 (line in Coconut source)
        approximates = approximate and self.width is None  #174 (line in Coconut source)
        if number is None:  #175 (line in Coconut source)
            raise Undecided("no solution or proof was found in many tries")  #176 (line in Coconut source)
        search = self.encoder.search  #177 (line in Coconut source)
        try:  #178 (line in Coconut source)
            possible = search.solve([*self.frames, *literals])  #179 (line in Coconut source)
        except Undecided:  #180 (line in Coconut source)
            # (the search for whole numbers can go on forever, but small ones may be enough)
            if approximates and self.with_few_bits(wanted, 3):  #182 (line in Coconut source)
                return [True,]  #183 (line in Coconut source)
            raise  #184 (line in Coconut source)
        if not possible:  #185 (line in Coconut source)
            self.blamed = [x for x, literal in zip(assumed, literals) if literal in search.blame]  # NOQA (a solver's state)  #186 (line in Coconut source)
            return [False,]  #189 (line in Coconut source)
        model = self.model()  #190 (line in Coconut source)
        examples = [x for x in self.encoder.quantified if search.whether(x.holds)]  #191 (line in Coconut source)
        if any([self.encoder.match(x) for x in examples]) or any(  #192 (line in Coconut source)
            [self.refuted(model, x) for x in examples]):  #193 (line in Coconut source)
            return []  #195 (line in Coconut source)
        if self.encoder.inexact or self.encoder.equalities:  #196 (line in Coconut source)
            if FALSE in _constants(model.evaluated(wanted)):  #197 (line in Coconut source)
                learned = self.encoder.refine()  #198 (line in Coconut source)
                if (  #199 (line in Coconut source)
                    approximates  #200 (line in Coconut source)
                    and number in (3, 12, 40)  #201 (line in Coconut source)
                    and self.with_few_bits(wanted, number)):  #202 (line in Coconut source)
                    return [True,]  #204 (line in Coconut source)
                if not learned:  #205 (line in Coconut source)
                    raise Undecided("the solution that was found isn't one")  #206 (line in Coconut source)
                return []  #207 (line in Coconut source)
        self.found = model  # NOQA (a solver's state)  #208 (line in Coconut source)
        return [True,]  #209 (line in Coconut source)


    def with_few_bits(self, wanted: T.List[SBV[bool]], number: int) -> bool:  #211 (line in Coconut source)
        """Look for small numbers, by bits, since products of numbers are hard without those."""  #212 (line in Coconut source)

        def solved(width: int) -> _coconut.typing.Optional[Model]:  #214 (line in Coconut source)
            smaller = OwnSolver(width, 3)  #215 (line in Coconut source)
            consume(map(smaller.constrain, wanted))  #216 (line in Coconut source)
            return smaller.found if smaller.check() == "sat" else None  #217 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(solved, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "Model": lambda: Model})  #214 (line in Coconut source)


        self.found = next((x for x in map(solved, {3: (4, 7), 12: (11,), 40: (18,)}[number]) if x is not None), None)  # NOQA (a solver's state)  #219 (line in Coconut source)
        return self.found is not None  #222 (line in Coconut source)


    def refuted(self, model: Model, x: Quantified) -> bool:  #224 (line in Coconut source)
        """Whether something that should be true of everything isn't in a solution: then that's learned."""  #225 (line in Coconut source)
        inside = {y: y for y in x.variables}  #226 (line in Coconut source)
        body = substituted({**{  #227 (line in Coconut source)
                    y: literalOf(y.kind, ((__coconut_none_coalesce_1__ if (__coconut_none_coalesce_1__ := model.values.get(y)) else zeroOf(y.kind) if __coconut_none_coalesce_1__ is None else __coconut_none_coalesce_1__) if TYPE_CHECKING else zeroOf(y.kind) if (__coconut_none_coalesce_1__ := model.values.get(y)) is None else __coconut_none_coalesce_1__))  #230 (line in Coconut source)
                    for y in variablesOf([x.body,]) if y not in inside},  #231 (line in Coconut source)
                **inside},  #233 (line in Coconut source)
            [x.body,],  #235 (line in Coconut source)
            model.applied  #236 (line in Coconut source)
            )[0]  #237 (line in Coconut source)
        other = OwnSolver(self.width, self.effort)  #238 (line in Coconut source)
        other.constrain(~body)  #239 (line in Coconut source)
        answer = other.check()  #240 (line in Coconut source)
        if answer == "unknown":  #241 (line in Coconut source)
            raise Undecided(other.reasonUnknown())  #242 (line in Coconut source)
        if answer == "sat":  #243 (line in Coconut source)
            found = T.cast(Model, other.found)  #244 (line in Coconut source)
            self.encoder.instance(x.holds, {  #245 (line in Coconut source)
                y: literalOf(y.kind, ((__coconut_none_coalesce_2__ if (__coconut_none_coalesce_2__ := found.values.get(y)) else zeroOf(y.kind) if __coconut_none_coalesce_2__ is None else __coconut_none_coalesce_2__) if TYPE_CHECKING else zeroOf(y.kind) if (__coconut_none_coalesce_2__ := found.values.get(y)) is None else __coconut_none_coalesce_2__))  #246 (line in Coconut source)
                for y in x.variables}  #247 (line in Coconut source)
                , x.body)  #248 (line in Coconut source)
        return answer == "sat"  #249 (line in Coconut source)

    # Solutions:


    def model(self) -> Model:  #253 (line in Coconut source)
        """What the search has found."""  #254 (line in Coconut source)
        encoder = self.encoder  #255 (line in Coconut source)
        small = encoder.search.numbers.smallest()  #256 (line in Coconut source)
        read = lambda kind, x: self.decoded(small, kind, x)  #257 (line in Coconut source)
        values = {  #258 (line in Coconut source)
            x: read(x.kind, found) for x, found in encoder.known.items()  #259 (line in Coconut source)
            if x.op == "variable" and not (isinstance)(x.kind, (KArray, KSet))}  #260 (line in Coconut source)
        tables = {  #262 (line in Coconut source)
            key: self.table(  #263 (line in Coconut source)
                [(tuple((read(y.kind, a) for y, a in zip(  #264 (line in Coconut source)
                    use.node.args[1:] if use.node.op == "select" else use.node.args,  #265 (line in Coconut source)
                    use.args))),  #266 (line in Coconut source)
                read(use.node.kind, use.result)) for use in uses], [  #267 (line in Coconut source)
                    i for i, use in enumerate(uses)  #269 (line in Coconut source)
                    if use.node.op == "select"  #270 (line in Coconut source)
                    and use.node.args[1] is encoder.elsewhere.get(use.node.args[1].kind)])  #271 (line in Coconut source)
            for key, uses in encoder.applied.items()}  #274 (line in Coconut source)
        functions = {key: x for key, x in tables.items() if not (isinstance)(key, SBV)}  #276 (line in Coconut source)
        arrays = {  #277 (line in Coconut source)
            key: ArrayModel(tuple(((k, v) for (k,), v in x.assocs)), x.default)  #278 (line in Coconut source)
            for key, x in tables.items() if (isinstance)(key, SBV) and key.op == "variable"}  #279 (line in Coconut source)
        return Model({**values, **arrays}, functions)  #281 (line in Coconut source)


    @_coconut_tco  #283 (line in Coconut source)
    def table(  #283 (line in Coconut source)
        self,  #284 (line in Coconut source)
        pairs: T.List[(_coconut.typing.Tuple[T.Any, T.Any])],  #285 (line in Coconut source)
        elsewhere: T.List[int]  #286 (line in Coconut source)
        ) -> ArrayModel:  #287 (line in Coconut source)
        """A function that has some values, and elsewhere one of them, or the one that it has most often."""  #288 (line in Coconut source)
        _coconut_where_results_0 = [v for _, v in pairs]  #292 (line in Coconut source)
        _coconut_where_default_0 = (  #293 (line in Coconut source)
            _coconut_where_results_0[elsewhere[0]] if elsewhere else max(_coconut_where_results_0, key=_coconut_where_results_0.count))  #294 (line in Coconut source)

        return _coconut_tail_call_of(ArrayModel)(  #289 (line in Coconut source)
            tuple(((k, v) for k, v in dict(pairs).items() if v != _coconut_where_default_0)), _coconut_where_default_0)  #290 (line in Coconut source)


    if TYPE_CHECKING:  #297 (line in Coconut source)
        @_coconut_tco  #297 (line in Coconut source)
        def decoded(self, small: Fraction, kind: Kind, x: T.Any) -> T.Any:  #297 (line in Coconut source)
            """A value, from what it is for the search."""  #297 (line in Coconut source)

            _coconut_case_fields_8 = _coconut_match_fields(None, KBool, 'KBool', 0)  # type: _coconut_matched_fields  #300 (line in Coconut source)
            _coconut_case_fields_9 = _coconut_match_fields(None, KBounded, 'KBounded', 2)  # type: _coconut_matched_fields  #301 (line in Coconut source)
            _coconut_case_fields_10 = _coconut_match_fields(None, KChar, 'KChar', 0)  # type: _coconut_matched_fields  #302 (line in Coconut source)
            _coconut_case_fields_11 = _coconut_match_fields(None, KUnbounded, 'KUnbounded', 0)  # type: _coconut_matched_fields  #303 (line in Coconut source)
            _coconut_case_fields_12 = _coconut_match_fields(None, Sum, 'Sum', 2)  # type: _coconut_matched_fields  #306 (line in Coconut source)
            _coconut_case_fields_13 = _coconut_match_fields(None, KTuple, 'KTuple', 1)  # type: _coconut_matched_fields  #311 (line in Coconut source)
            _coconut_case_fields_14 = _coconut_match_fields(None, Parts, 'Parts', 2)  # type: _coconut_matched_fields  #311 (line in Coconut source)
            _coconut_case_fields_15 = _coconut_match_fields(None, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #314 (line in Coconut source)
            _coconut_case_fields_16 = _coconut_match_fields(None, Parts, 'Parts', 2)  # type: _coconut_matched_fields  #314 (line in Coconut source)
            _coconut_case_fields_17 = _coconut_match_fields(None, KSet, 'KSet', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
            _coconut_case_fields_18 = _coconut_match_fields(None, KArray, 'KArray', 2)  # type: _coconut_matched_fields  #324 (line in Coconut source)
            _coconut_case_instance_3 = _coconut.instance_of(KBool, _coconut.typing.cast(KBool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #300 (line in Coconut source)
            if _coconut.is_instance(kind, _coconut_case_instance_3):  #300 (line in Coconut source)
                return self.encoder.search.whether(x)  #300 (line in Coconut source)
            if _coconut.isinstance(kind, KBounded):  #301 (line in Coconut source)
                return self.word(x)  #301 (line in Coconut source)
            _coconut_case_instance_4 = _coconut.instance_of(KChar, _coconut.typing.cast(KChar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #302 (line in Coconut source)
            if _coconut.is_instance(kind, _coconut_case_instance_4):  #302 (line in Coconut source)
                return chr(self.word(x))  #302 (line in Coconut source)
            _coconut_case_instance_5 = _coconut.instance_of(KUnbounded, _coconut.typing.cast(KUnbounded, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #303 (line in Coconut source)
            _coconut_case_item_0 = x  #303 (line in Coconut source)
            if _coconut.is_instance(kind, _coconut_case_instance_5) and _coconut.bool():  #303 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_0, list)  #303 (line in Coconut source)
                _coconut_case_x_0 = _coconut_case_item_0  #304 (line in Coconut source)
                return (self.word(_coconut_case_x_0) - (2**len(_coconut_case_x_0) if self.encoder.search.whether(_coconut_case_x_0[-1]) else 0))  #304 (line in Coconut source)
            if _coconut.isinstance(x, Sum):  #306 (line in Coconut source)
                _coconut_case_kind_1 = _coconut_case_x_1 = _coconut_sentinel  #306 (line in Coconut source)
                _coconut_where_number_0, _coconut_where_beside_0 = self.encoder.value_of(_coconut_case_x_1)  #309 (line in Coconut source)
                _coconut_where_value_0 = _coconut_where_number_0 + _coconut_where_beside_0 * small  #310 (line in Coconut source)
                return (int(_coconut_where_value_0) if _coconut_case_kind_1 == KUnbounded() else Fraction(_coconut_where_value_0))  #307 (line in Coconut source)

            _coconut_case_item_1 = x  #311 (line in Coconut source)
            if _coconut.isinstance(kind, KTuple) and _coconut.bool():  #311 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, Parts)  #311 (line in Coconut source)
                _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Parts)(_coconut_case_item_1))[1]  #311 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #311 (line in Coconut source)
                assert _coconut.len(_coconut_case_item_2) == 1  #311 (line in Coconut source)
                parts = _coconut.data_fields_tuple(_coconut.fields_of(KTuple)(kind))[0]  #311 (line in Coconut source)
                _coconut_case_fields_19 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #311 (line in Coconut source)
                return tuple(  #311 (line in Coconut source)
                    (self.decoded(small, part, y) for part, y in zip(parts, _coconut_case_fields_19)))  #312 (line in Coconut source)
            _coconut_case_item_3 = x  #314 (line in Coconut source)
            if _coconut.isinstance(kind, KADT) and _coconut.bool():  #314 (line in Coconut source)
                _coconut_case_kind_2 = _coconut_case_fields_20 = _coconut_sentinel  #314 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_3, Parts)  #314 (line in Coconut source)
                tag = _coconut.data_fields_tuple(_coconut.fields_of(Parts)(_coconut_case_item_3))[0]  #314 (line in Coconut source)
                _coconut_where_number_1 = self.word(tag)  #317 (line in Coconut source)
                _coconut_where_con_1 = constructors(_coconut_case_kind_2)[_coconut_where_number_1]  #318 (line in Coconut source)
                _coconut_where_args_0 = [  #319 (line in Coconut source)
                    self.decoded(small, field, y)  #320 (line in Coconut source)
                    for (_, field), y in zip(_coconut_where_con_1.fields, _coconut_case_fields_20[_coconut_where_number_1])]  #321 (line in Coconut source)
                return (_coconut_where_con_1.make(*_coconut_where_args_0) if _coconut_where_con_1.fields else _coconut_where_con_1.make)  #315 (line in Coconut source)

            if _coconut.isinstance(kind, KSet):  #323 (line in Coconut source)
                return frozenset()  #323 (line in Coconut source)
            if _coconut.isinstance(kind, KArray):  #324 (line in Coconut source)
                value = _coconut.data_fields_tuple(_coconut.fields_of(KArray)(kind))[1]  #324 (line in Coconut source)
                return ArrayModel((), zeroOf(value))  #324 (line in Coconut source)

            raise _coconut.NotImplementedError  #297 (line in Coconut source)
    else:  #297 (line in Coconut source)
        @_coconut_tco  #297 (line in Coconut source)
        @_coconut_match_params('0 self, small, kind, x', {"small": 'Fraction', "kind": 'Kind', "x": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #297 (line in Coconut source)
        def decoded(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #297 (line in Coconut source)
            """A value, from what it is for the search."""  #297 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #297 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #297 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #297 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #297 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #297 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #297 (line in Coconut source)
            if not TYPE_CHECKING:  #297 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_sentinel  #297 (line in Coconut source)
            if not _coconut_match_check_1:  #300 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #300 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("self" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #300 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[2]  #300 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #300 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, KBool if TYPE_CHECKING or _coconut_type(KBool) is _coconut_type else _coconut_checkable(KBool)):  #300 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, KBool, 'KBool', 0)  # type: _coconut_matched_fields  #300 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_18  #300 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #300 (line in Coconut source)
                            if not _coconut_match_kwargs:  #300 (line in Coconut source)
                                _coconut_match_check_1 = True  #300 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #300 (line in Coconut source)
                            _coconut_match_check_1 = None  #300 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_17, KBool, 'KBool', 0, ())  #300 (line in Coconut source)
                if _coconut_match_check_1:  #300 (line in Coconut source)
                    self = _coconut_match_set_name_self  #300 (line in Coconut source)
                    x = _coconut_match_set_name_x  #300 (line in Coconut source)

                    return _coconut_tail_call_of(self.encoder.search.whether)(x)  #300 (line in Coconut source)

            if not _coconut_match_check_1:  #301 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #301 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("self" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #301 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #301 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[2]  #301 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #301 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_20, KBounded if TYPE_CHECKING or _coconut_type(KBounded) is _coconut_type else _coconut_checkable(KBounded)):  #301 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_20, KBounded, 'KBounded', 2)  # type: _coconut_matched_fields  #301 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_21  #301 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #301 (line in Coconut source)
                            if not _coconut_match_kwargs:  #301 (line in Coconut source)
                                _coconut_match_check_1 = True  #301 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #301 (line in Coconut source)
                            _coconut_match_check_1 = None  #301 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_20, KBounded, 'KBounded', 2, ())  #301 (line in Coconut source)
                if _coconut_match_check_1:  #301 (line in Coconut source)
                    self = _coconut_match_set_name_self  #301 (line in Coconut source)
                    x = _coconut_match_set_name_x  #301 (line in Coconut source)

                    return _coconut_tail_call_of(self.word)(x)  #301 (line in Coconut source)

            if not _coconut_match_check_1:  #302 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #302 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("self" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #302 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[2]  #302 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #302 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_23, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar)):  #302 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, KChar, 'KChar', 0)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24  #302 (line in Coconut source)
                        if _coconut_match_temp_25 is not None:  #302 (line in Coconut source)
                            if not _coconut_match_kwargs:  #302 (line in Coconut source)
                                _coconut_match_check_1 = True  #302 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #302 (line in Coconut source)
                            _coconut_match_check_1 = None  #302 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_23, KChar, 'KChar', 0, ())  #302 (line in Coconut source)
                if _coconut_match_check_1:  #302 (line in Coconut source)
                    self = _coconut_match_set_name_self  #302 (line in Coconut source)
                    x = _coconut_match_set_name_x  #302 (line in Coconut source)

                    return chr(self.word(x))  #302 (line in Coconut source)

            if not _coconut_match_check_1:  #303 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #303 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("self" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #303 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #303 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[2]  #303 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #303 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_26, KUnbounded if TYPE_CHECKING or _coconut_type(KUnbounded) is _coconut_type else _coconut_checkable(KUnbounded)):  #303 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_26, KUnbounded, 'KUnbounded', 0)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                        if (_coconut_match_temp_28 is not None) and ((_coconut.isinstance)(_coconut_match_temp_27, list)):  #303 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_27  #303 (line in Coconut source)
                            if not _coconut_match_kwargs:  #303 (line in Coconut source)
                                _coconut_match_check_1 = True  #303 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #303 (line in Coconut source)
                            _coconut_match_check_1 = None  #303 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_26, KUnbounded, 'KUnbounded', 0, ())  #303 (line in Coconut source)
                if _coconut_match_check_1:  #303 (line in Coconut source)
                    self = _coconut_match_set_name_self  #303 (line in Coconut source)
                    x = _coconut_match_set_name_x  #303 (line in Coconut source)

                    return (self.word(x) - (2**len(x) if self.encoder.search.whether(x[-1]) else 0))  #304 (line in Coconut source)

            if not _coconut_match_check_1:  #306 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #306 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("small" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("x" in _coconut_match_kwargs)):  #306 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #306 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("small")  #306 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("kind")  #306 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("x")  #306 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_32, Sum if TYPE_CHECKING or _coconut_type(Sum) is _coconut_type else _coconut_checkable(Sum)):  #306 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_temp_29  #306 (line in Coconut source)
                        _coconut_match_set_name_small = _coconut_match_temp_30  #306 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_31  #306 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32  #306 (line in Coconut source)
                        _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, Sum, 'Sum', 2)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                        if _coconut_match_temp_33 is not None:  #306 (line in Coconut source)
                            if not _coconut_match_kwargs:  #306 (line in Coconut source)
                                _coconut_match_check_1 = True  #306 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #306 (line in Coconut source)
                            _coconut_match_check_1 = None  #306 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_32, Sum, 'Sum', 2, ())  #306 (line in Coconut source)
                if _coconut_match_check_1:  #306 (line in Coconut source)
                    self = _coconut_match_set_name_self  #306 (line in Coconut source)
                    small = _coconut_match_set_name_small  #306 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #306 (line in Coconut source)
                    x = _coconut_match_set_name_x  #306 (line in Coconut source)

                    _coconut_where_number_0, _coconut_where_beside_0 = self.encoder.value_of(x)  #309 (line in Coconut source)
                    _coconut_where_value_0 = _coconut_where_number_0 + _coconut_where_beside_0 * small  #310 (line in Coconut source)
                    if kind == KUnbounded():  #307 (line in Coconut source)
                        return int(_coconut_where_value_0)  #307 (line in Coconut source)
                    return _coconut_tail_call_of(Fraction)(_coconut_where_value_0)  #307 (line in Coconut source)


            if not _coconut_match_check_1:  #311 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #311 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("self" not in _coconut_match_kwargs) and ("small" not in _coconut_match_kwargs):  #311 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #311 (line in Coconut source)
                    _coconut_match_set_name_small = _coconut_match_args[1]  #311 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[2]  #311 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[3]  #311 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_34, KTuple if TYPE_CHECKING or _coconut_type(KTuple) is _coconut_type else _coconut_checkable(KTuple))) and (_coconut.isinstance(_coconut_match_temp_35, Parts if TYPE_CHECKING or _coconut_type(Parts) is _coconut_type else _coconut_checkable(Parts))):  #311 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_34, KTuple, 'KTuple', 1)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_35, Parts, 'Parts', 2)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                        if (_coconut_match_temp_36 is not None) and (_coconut_match_temp_16 is not None):  #311 (line in Coconut source)
                            _coconut_match_set_name_parts = _coconut_match_temp_36[0]  #311 (line in Coconut source)
                            _coconut_match_temp_37 = _coconut_match_temp_16[1]  #311 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_37, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_37) == 1):  #311 (line in Coconut source)
                                _coconut_match_set_name_fields = _coconut_match_temp_37[0]  #311 (line in Coconut source)
                                if not _coconut_match_kwargs:  #311 (line in Coconut source)
                                    _coconut_match_check_1 = True  #311 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #311 (line in Coconut source)
                            _coconut_match_check_1 = None  #311 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_34, KTuple, 'KTuple', 1, ())  #311 (line in Coconut source)
                if _coconut_match_check_1:  #311 (line in Coconut source)
                    self = _coconut_match_set_name_self  #311 (line in Coconut source)
                    small = _coconut_match_set_name_small  #311 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #311 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #311 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #311 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(self, small, KTuple(parts), Parts(_, (fields,)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #311 (line in Coconut source)

                    return tuple(  #311 (line in Coconut source)
                        (self.decoded(small, part, y) for part, y in zip(parts, fields)))  #312 (line in Coconut source)

            if not _coconut_match_check_1:  #314 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #314 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("self" not in _coconut_match_kwargs) and ("small" not in _coconut_match_kwargs) and ("kind" not in _coconut_match_kwargs):  #314 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #314 (line in Coconut source)
                    _coconut_match_set_name_small = _coconut_match_args[1]  #314 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[2]  #314 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[2]  #314 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[3]  #314 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_38, KADT if TYPE_CHECKING or _coconut_type(KADT) is _coconut_type else _coconut_checkable(KADT))) and ((not TYPE_CHECKING and _coconut_match_temp_16 is _coconut_match_temp_39 or _coconut.isinstance(_coconut_match_temp_39, Parts if TYPE_CHECKING or _coconut_type(Parts) is _coconut_type else _coconut_checkable(Parts)))):  #314 (line in Coconut source)
                        _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #314 (line in Coconut source)
                        _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_39, Parts, 'Parts', 2) if TYPE_CHECKING or _coconut_match_temp_16 is not _coconut_match_temp_39 else _coconut_match_temp_39  # type: _coconut_matched_fields  #314 (line in Coconut source)
                        if (_coconut_match_temp_40 is not None) and (_coconut_match_temp_41 is not None):  #314 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_41[0]  #314 (line in Coconut source)
                            _coconut_match_set_name_fields = _coconut_match_temp_41[1]  #314 (line in Coconut source)
                            if not _coconut_match_kwargs:  #314 (line in Coconut source)
                                _coconut_match_check_1 = True  #314 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #314 (line in Coconut source)
                            _coconut_match_check_1 = None  #314 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_38, KADT, 'KADT', 3, ())  #314 (line in Coconut source)
                if _coconut_match_check_1:  #314 (line in Coconut source)
                    self = _coconut_match_set_name_self  #314 (line in Coconut source)
                    small = _coconut_match_set_name_small  #314 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #314 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #314 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #314 (line in Coconut source)

                    _coconut_where_number_1 = self.word(tag)  #317 (line in Coconut source)
                    _coconut_where_con_1 = constructors(kind)[_coconut_where_number_1]  #318 (line in Coconut source)
                    _coconut_where_args_0 = [self.decoded(small, field, y)  #320 (line in Coconut source)
                        for (_, field), y in zip(_coconut_where_con_1.fields, fields[_coconut_where_number_1])]  #321 (line in Coconut source)
                    if _coconut_where_con_1.fields:  #315 (line in Coconut source)
                        return _coconut_tail_call_of(_coconut_where_con_1.make)(*_coconut_where_args_0)  #315 (line in Coconut source)
                    return _coconut_where_con_1.make  #315 (line in Coconut source)


            if not _coconut_match_check_1:  #323 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #323 (line in Coconut source)
                if _coconut_match_args_len == 4:  #323 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_args[2]  #323 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_42, KSet if TYPE_CHECKING or _coconut_type(KSet) is _coconut_type else _coconut_checkable(KSet)):  #323 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, KSet, 'KSet', 1)  # type: _coconut_matched_fields  #323 (line in Coconut source)
                        if _coconut_match_temp_43 is not None:  #323 (line in Coconut source)
                            if not _coconut_match_kwargs:  #323 (line in Coconut source)
                                _coconut_match_check_1 = True  #323 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #323 (line in Coconut source)
                            _coconut_match_check_1 = None  #323 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_42, KSet, 'KSet', 1, ())  #323 (line in Coconut source)
                if _coconut_match_check_1:  #323 (line in Coconut source)

                    return frozenset()  #323 (line in Coconut source)

            if not _coconut_match_check_1:  #324 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #324 (line in Coconut source)
                if _coconut_match_args_len == 4:  #324 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[2]  #324 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_44, KArray if TYPE_CHECKING or _coconut_type(KArray) is _coconut_type else _coconut_checkable(KArray)):  #324 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, KArray, 'KArray', 2)  # type: _coconut_matched_fields  #324 (line in Coconut source)
                        if _coconut_match_temp_45 is not None:  #324 (line in Coconut source)
                            _coconut_match_set_name_value = _coconut_match_temp_45[1]  #324 (line in Coconut source)
                            if not _coconut_match_kwargs:  #324 (line in Coconut source)
                                _coconut_match_check_1 = True  #324 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #324 (line in Coconut source)
                            _coconut_match_check_1 = None  #324 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_44, KArray, 'KArray', 2, ())  #324 (line in Coconut source)
                if _coconut_match_check_1:  #324 (line in Coconut source)
                    value = _coconut_match_set_name_value  #324 (line in Coconut source)

                    return _coconut_tail_call_of(ArrayModel)((), zeroOf(value))  #324 (line in Coconut source)


            if not _coconut_match_check_1:  #297 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def decoded', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #297 (line in Coconut source)




    def word(self, bits: T.List[int]) -> int:  #326 (line in Coconut source)
        return sum((1 << i for i, bit in enumerate(bits) if self.encoder.search.whether(bit)))  #327 (line in Coconut source)

    # Optimizing:


    @_coconut_tco  #331 (line in Coconut source)
    def maximize(self, x: SBV[T.Any]) -> _coconut.typing.Optional[Optimum]:  #331 (line in Coconut source)
        """The most that something can be while all constraints hold, or None if they can't."""  #332 (line in Coconut source)
        # (the search has to know about it before it finds the first solution)
        found = self.encoder.encode(x)  #334 (line in Coconut source)
        if not self.solvable([]):  #335 (line in Coconut source)
            return None  #336 (line in Coconut source)
        if (_coconut.isinstance)(found, (list, int)):  #338 (line in Coconut source)
            return _coconut_tail_call_of(self.most_of_word)(x, found)  #338 (line in Coconut source)
        return _coconut_tail_call_of(self.most_of_sum)(found)  #339 (line in Coconut source)


    @_coconut_tco  #342 (line in Coconut source)
    def solvable(self, literals: T.List[int]) -> bool:  #342 (line in Coconut source)
        """Whether there's a solution in which some literals are true as well."""  #343 (line in Coconut source)
        return _coconut_tail_call_of(_first_answer)(  #344 (line in Coconut source)
            lambda number: self.attempt(  #345 (line in Coconut source)
                number if number < self.effort else None, [],  #346 (line in Coconut source)
                literals,  #348 (line in Coconut source)
                [x for level in self.asserted for x in level],  #349 (line in Coconut source)
                False), 0)  #350 (line in Coconut source)


    def most_of_word(self, x: SBV[T.Any], bits: T.Any) -> Optimum:  #355 (line in Coconut source)
        """The highest word, bit by bit from the highest."""  #356 (line in Coconut source)
        each = [bits,] if (_coconut.isinstance)(bits, int) else bits[::-1]  #357 (line in Coconut source)
        signed = (  #358 (line in Coconut source)
            ((isinstance)(x.kind, KBounded) and x.kind.signed) or x.kind == KUnbounded())  #359 (line in Coconut source)
        self.solvable(reduce(  #361 (line in Coconut source)
            lambda known, bit: [*known, bit if self.solvable([*known, bit]) else -bit],  #362 (line in Coconut source)
            [-each[0], *each[1:]] if signed else each,  #363 (line in Coconut source)
            T.cast(T.List[int], [])))  #364 (line in Coconut source)
        return Optimum(T.cast(Model, self.found).value(x), 0, 0)  #366 (line in Coconut source)


    def most_of_sum(self, x: Sum) -> Optimum:  #368 (line in Coconut source)
        """The highest number, by way of simplex's optimum for each solution."""  #369 (line in Coconut source)
        if not x.parts:  #370 (line in Coconut source)
            return Optimum(x.constant, 0, 0)  #371 (line in Coconut source)
        whole = self.encoder.is_whole(x)  #372 (line in Coconut source)
        now = self.encoder.value_of(x)[0]  #373 (line in Coconut source)
        limit = self.limit(x)  #374 (line in Coconut source)
        if limit is None:  #375 (line in Coconut source)
            if self.encoder.inexact or self.encoder.quantified:  #376 (line in Coconut source)
                raise Undecided("whether there's a maximum isn't known")  #377 (line in Coconut source)
            return Optimum(None, 1, 0)  #378 (line in Coconut source)
        best = _beside_nothing(  #379 (line in Coconut source)
            self.climb(x, now, None, limit[0] // 1)  #380 (line in Coconut source)
            ) if whole else self.leap(x, limit)  #381 (line in Coconut source)
        if best is None:  #382 (line in Coconut source)
            return Optimum(None, 1, 0)  #383 (line in Coconut source)
        value, beside = best  #384 (line in Coconut source)
        self.solvable([] if beside else [-self.encoder.is_at_most(x, value, True),])  #385 (line in Coconut source)
        return Optimum(value, 0, beside)  #386 (line in Coconut source)


    @_coconut_tco  #388 (line in Coconut source)
    def limit(self, x: Sum) -> _coconut.typing.Optional[Near]:  #388 (line in Coconut source)
        """How much something can be with the bounds of the last solution."""  #389 (line in Coconut source)
        var = self.encoder.total(x.parts, self.encoder.is_whole(Sum(x.parts, 0)))  #390 (line in Coconut source)
        found = self.encoder.search.numbers.maximize(var)  #391 (line in Coconut source)
        if found is None:  #392 (line in Coconut source)
            return None  #392 (line in Coconut source)
        return _coconut_tail_call_of(near)(found[0] + x.constant, found[1])  #392 (line in Coconut source)


    @_coconut_tco  #394 (line in Coconut source)
    def leap(self, x: Sum, limit: Near) -> _coconut.typing.Optional[Near]:  #394 (line in Coconut source)
        """Go from the limit of one solution to that of a better one, until there isn't any."""  #395 (line in Coconut source)
        while True:  #394 (line in Coconut source)
            if not self.solvable([-self.encoder.is_at_most(x, limit[0], limit[1] < 0),]):  #396 (line in Coconut source)
                return _coconut_tail_call_of(near)(limit[0], min(limit[1], 0))  #397 (line in Coconut source)
            further = self.limit(x)  #398 (line in Coconut source)
            if further is None:  #399 (line in Coconut source)
                return None  #399 (line in Coconut source)
            _coconut_tre_method_0 = self.leap  #399 (line in Coconut source)
            try:  #399 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #399 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #399 (line in Coconut source)
                _coconut_tre_check_0 = False  #399 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #399 (line in Coconut source)
                (x, limit,) = (x, further,)  #399 (line in Coconut source)
                continue  #399 (line in Coconut source)
            else:  #399 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)(x, further)  #399 (line in Coconut source)
            return None  #394 (line in Coconut source)

    if not TYPE_CHECKING:  #394 (line in Coconut source)
        global _coconut_recursive_func_0  #394 (line in Coconut source)
        _coconut_recursive_func_0 = leap  #394 (line in Coconut source)


    @_coconut_tco  #401 (line in Coconut source)
    def climb(self, x: Sum, low: int, high: _coconut.typing.Optional[int], goal: int) -> _coconut.typing.Optional[int]:  #401 (line in Coconut source)
        """The same for whole numbers, which may not get as far as the limit."""  #402 (line in Coconut source)
        while True:  #401 (line in Coconut source)
            if high is not None and low >= high:  #403 (line in Coconut source)
                return low  #404 (line in Coconut source)
            target = goal if goal > low and (high is None or goal <= high) else low + 1  #405 (line in Coconut source)
            if not self.solvable([-self.encoder.is_at_most(x, target, True),]):  #406 (line in Coconut source)
                _coconut_tre_method_0 = self.climb  #407 (line in Coconut source)
                try:  #407 (line in Coconut source)
                    _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_1 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #407 (line in Coconut source)
                except (_coconut.NameError, _coconut.AttributeError):  #407 (line in Coconut source)
                    _coconut_tre_check_0 = False  #407 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #407 (line in Coconut source)
                    (x, low, high, goal,) = (x, low, target - 1, (low + target) // 2,)  #407 (line in Coconut source)
                    continue  #407 (line in Coconut source)
                else:  #407 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_tre_method_0)(x, low, target - 1, (low + target) // 2)  #407 (line in Coconut source)

            now = self.encoder.value_of(x)[0]  #408 (line in Coconut source)
            further = self.limit(x)  #409 (line in Coconut source)
            if further is None:  #410 (line in Coconut source)
                return None  #410 (line in Coconut source)
            _coconut_tre_method_0 = self.climb  #410 (line in Coconut source)
            try:  #410 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_1 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #410 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #410 (line in Coconut source)
                _coconut_tre_check_0 = False  #410 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #410 (line in Coconut source)
                (x, low, high, goal,) = (x, now, high, further[0] // 1,)  #410 (line in Coconut source)
                continue  #410 (line in Coconut source)
            else:  #410 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)(x, now, high, further[0] // 1)  #410 (line in Coconut source)
            return None  #401 (line in Coconut source)


    if not TYPE_CHECKING:  #401 (line in Coconut source)
        global _coconut_recursive_func_1  #401 (line in Coconut source)
        _coconut_recursive_func_1 = climb  #401 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #410 (line in Coconut source)

@_coconut_tco  #413 (line in Coconut source)
def _beside_nothing(x: _coconut.typing.Optional[int]) -> _coconut.typing.Optional[Near]:  #413 (line in Coconut source)
    if x is None:  #413 (line in Coconut source)
        return None  #413 (line in Coconut source)
    return _coconut_tail_call_of(near)(x, 0)  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_beside_nothing)  #413 (line in Coconut source)


@_coconut_tco  #416 (line in Coconut source)
def _first_answer(attempt: _coconut.typing.Callable[[int], T.List[bool]], number: int) -> bool:  #416 (line in Coconut source)
    while True:  #416 (line in Coconut source)
        answers = attempt(number)  #417 (line in Coconut source)
        if answers:  #418 (line in Coconut source)
            return answers[0]  #418 (line in Coconut source)
        try:  #418 (line in Coconut source)
            _coconut_tre_check_0 = _first_answer is _coconut_recursive_func_2  #418 (line in Coconut source)
        except _coconut.NameError:  #418 (line in Coconut source)
            _coconut_tre_check_0 = False  #418 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #418 (line in Coconut source)
            (attempt, number,) = (attempt, number + 1,)  #418 (line in Coconut source)
            continue  #418 (line in Coconut source)
        else:  #418 (line in Coconut source)
            return _coconut_tail_call_of(_first_answer)(attempt, number + 1)  #418 (line in Coconut source)
        return None  #416 (line in Coconut source)


_coconut_recursive_func_2 = _first_answer  #416 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_answer)  #416 (line in Coconut source)


def _constants(xs: _coconut.typing.Iterable[SBV[T.Any]]) -> T.Set[SBV[T.Any]]:  #421 (line in Coconut source)
    return {x for x in xs if x.op == "literal"}  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constants)  #421 (line in Coconut source)


__all__ = ["Model", "Optimum", "OwnSolver", "zeroOf"]  #426 (line in Coconut source)
