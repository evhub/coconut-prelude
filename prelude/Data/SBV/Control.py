#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xadc9c194

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/SBV/Control.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Control: asking a solver questions while a problem is being described, whose answers can
decide what to ask next. A query is an action like those that make variables and constraints, and
runSMT runs all of them.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from inspect import signature  #8 (line in Coconut source)

from prelude.base.io import putStrLn  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.foldable import traverse  #12 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.types import error  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Data.SBV.Core.Data import ArrayModel  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import make  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBV  #15 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import kindOfType  #16 (line in Coconut source)
from prelude.Data.SBV.Core.Model import Condition  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Model import condition  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sNot  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Model import sOr  #17 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import constrain  #18 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import io  #18 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import namedConstraint  #18 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import Query  #18 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import softConstrain  #18 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import State  #18 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import Symbolic  #18 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import withState  #18 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import free as freshVar  #21 (line in Coconut source)
from prelude.Data.SBV.Core.Symbolic import free_ as freshVar_  #21 (line in Coconut source)
from prelude.Data.SBV.Provers import coreOf  #22 (line in Coconut source)
from prelude.Data.SBV.Provers import modelOf  #22 (line in Coconut source)
from prelude.Data.SBV.Provers import resultOf  #22 (line in Coconut source)
from prelude.Data.SBV.Provers import SMTModel  #22 (line in Coconut source)
from prelude.Data.SBV.Provers import SMTResult  #22 (line in Coconut source)

from prelude.typevars import TypeForm  #24 (line in Coconut source)
from prelude.util import field_types  #25 (line in Coconut source)
from prelude.util import type_parts  #25 (line in Coconut source)


class _coconut_union_CheckSatResult(_coconut.union_base):  #28 (line in Coconut source)
    """
    data CheckSatResult = Sat | DSat (Maybe String) | Unsat | Unk
    -- whether the constraints can be true
    """  #32 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Sat], _coconut.typing.Type[Unsat], _coconut.typing.Type[Unk]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_CheckSatResult]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('Sat', 'Unsat', 'Unk')  #28 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_CheckSatResult = _coconut.class_named(_coconut_py_str('CheckSatResult'))(_coconut_union_CheckSatResult)  #28 (line in Coconut source)
class Sat(_coconut_union_CheckSatResult, _coconut.collections.namedtuple("Sat", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class Unsat(_coconut_union_CheckSatResult, _coconut.collections.namedtuple("Unsat", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class Unk(_coconut_union_CheckSatResult, _coconut.collections.namedtuple("Unk", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)



if TYPE_CHECKING:  #28 (line in Coconut source)
    CheckSatResult: _coconut.typing.TypeAlias = Sat | Unsat | Unk  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union_CheckSatResult.__union_variants__ = (Sat, Unsat, Unk)  #28 (line in Coconut source)
    _coconut_union_CheckSatResult.__union__ = _coconut_union_CheckSatResult  #28 (line in Coconut source)
    CheckSatResult = _coconut_union_CheckSatResult  #28 (line in Coconut source)

if TYPE_CHECKING:  #38 (line in Coconut source)
    def _answer(answer: str) -> CheckSatResult:  #38 (line in Coconut source)

        if answer == "sat":  #40 (line in Coconut source)
            return Sat()  #40 (line in Coconut source)
        if answer == "unsat":  #41 (line in Coconut source)
            return Unsat()  #41 (line in Coconut source)
        return Unk()  #42 (line in Coconut source)


else:  #38 (line in Coconut source)
    @_coconut_match_params('1 answer', {"answer": 'str', "return": 'CheckSatResult'})  #38 (line in Coconut source)
    def _answer(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
        if not _coconut_match_check_0:  #40 (line in Coconut source)
            if _coconut_match_args_len == 1:  #40 (line in Coconut source)
                if _coconut_match_args[0] == "sat":  #40 (line in Coconut source)
                    if not _coconut_match_kwargs:  #40 (line in Coconut source)
                        _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)

                return Sat()  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if _coconut_match_args_len == 1:  #41 (line in Coconut source)
                if _coconut_match_args[0] == "unsat":  #41 (line in Coconut source)
                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                        _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)

                return Unsat()  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            if _coconut_match_args_len == 1:  #42 (line in Coconut source)
                if not _coconut_match_kwargs:  #42 (line in Coconut source)
                    _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)

                return Unk()  #42 (line in Coconut source)



        if _coconut_match_check_0 is False:  #38 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _answer', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #45 (line in Coconut source)

def query(m: Query[_coconut_typevar_A_0]) -> Symbolic[_coconut_typevar_A_0]:  #45 (line in Coconut source)
    """
    query :: Query a -> Symbolic a
    -- where questions begin. They're the same kind of action here as what describes the problem, so
    --  this only says so to readers
    """  #50 (line in Coconut source)
    return m  #51 (line in Coconut source)


#: checkSat :: Query CheckSatResult
if not TYPE_CHECKING: _coconut_lazy_annotate_def(query)  #45 (line in Coconut source)


checkSat: Query[CheckSatResult] = withState(lambda state: _answer(state.check()))  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def checkSatAssuming(xs: _coconut.typing.Iterable[Condition]) -> Query[CheckSatResult]:  #58 (line in Coconut source)
    """
    checkSatAssuming :: [SBool] -> Query CheckSatResult
    -- whether the constraints can be true together with some more, only for this question
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(withState)(lambda state: _answer(state.check(list(map(condition, xs)))))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkSatAssuming)  #58 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def checkSatAssumingWithUnsatisfiableSet(  #66 (line in Coconut source)
    xs: _coconut.typing.Iterable[SBV[bool]]  #67 (line in Coconut source)
    ) -> Query[(_coconut.typing.Tuple[CheckSatResult, Maybe[T.List[SBV[bool]]]])]:  #68 (line in Coconut source)
    """
    checkSatAssumingWithUnsatisfiableSet :: [SBool] -> Query (CheckSatResult, Maybe [SBool])
    -- the same, and which of them can't be true together with the constraints
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(withState)(_coconut_partial(_check_assuming, list(xs)))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkSatAssumingWithUnsatisfiableSet)  #66 (line in Coconut source)


def _check_assuming(  #76 (line in Coconut source)
    xs: T.List[SBV[bool]],  #77 (line in Coconut source)
    state: State) -> (  #78 (line in Coconut source)
    _coconut.typing.Tuple[CheckSatResult, Maybe[T.List[SBV[bool]]]]):  #79 (line in Coconut source)
    answer = state.check(xs)  #80 (line in Coconut source)
    blamed = [x for x in xs if any((x is y for y in state.started().blamed))]  #81 (line in Coconut source)
    return (_answer(answer), Just(blamed) if answer == "unsat" else nothing)  #82 (line in Coconut source)


#: ensureSat :: Query ()
#: -- an error unless the constraints can be true
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_assuming)  #76 (line in Coconut source)


ensureSat: Query[Unit] = withState(lambda state: _ensure(state.check()))  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _ensure(answer: str) -> Unit:  #90 (line in Coconut source)
    if answer == "sat":  #90 (line in Coconut source)
        return ()  #90 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #90 (line in Coconut source)
        f"ensureSat: expected a solution, but the solver says {answer}")  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ensure)  #90 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #95 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def getValue(x: SBV[_coconut_typevar_A_1]) -> Query[_coconut_typevar_A_1]:  #95 (line in Coconut source)
    """
    getValue :: SymVal a => SBV a -> Query a
    -- what something is in the solution that was found last
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(withState)(lambda state: _solution(state).value(x))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getValue)  #95 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _solution(state: State) -> T.Any:  #103 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := state.model()) is None:  #104 (line in Coconut source)
        return _coconut_tail_call_of(error)("there's no solution to look at: checkSat comes first")  #104 (line in Coconut source)
    return __coconut_none_coalesce_0__  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_solution)  #103 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def getFunction(name: str, tp: T.Any) -> Query[ArrayModel]:  #107 (line in Coconut source)
    """
    getFunction :: SMTFunction fun a r => fun -> Query (Either (String, (Bool, Maybe [String], SMTFunc)) ([(a, r)], r))
    -- a function in the solution, by its name and type, as an array of tuples of arguments
    """  #111 (line in Coconut source)
    _coconut_where_kind_0: T.Any = kindOfType(tp)  #117 (line in Coconut source)


    #: getModel :: Query SMTModel
    return _coconut_tail_call_of(withState)(lambda state: ((  #112 (line in Coconut source)
        ArrayModel((), _solution(state).value(make(  #113 (line in Coconut source)
            "app", (name,  #114 (line in Coconut source)
        _coconut_where_kind_0.args, _coconut_where_kind_0.result), (),  #112 (line in Coconut source)
            _coconut_where_kind_0.result)))) if  #114 (line in Coconut source)
        (__coconut_none_coalesce_1__ := _solution(state).functions.get((name,  #112 (line in Coconut source)
            _coconut_where_kind_0.args, _coconut_where_kind_0.result))) is None else __coconut_none_coalesce_1__))  #114 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getFunction)  #107 (line in Coconut source)


getModel: Query[SMTModel] = withState(lambda state: modelOf(state, _solution(state)))  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)

#: getSMTResult :: Query SMTResult
#: -- the answer and the solution together
getSMTResult: Query[SMTResult] = withState(lambda state: resultOf(state, state.check()))  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)

#: getUnsatCore :: Query [String]
#: -- the names of constraints that can't all be true, after an Unsat
getUnsatCore: Query[T.List[str]] = withState(_coconut_base_compose(coreOf, (list, 0, False)))  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)

#: getUnknownReason :: Query SMTReasonUnknown
getUnknownReason: Query[str] = withState(lambda state: state.started().reasonUnknown())  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #132 (line in Coconut source)

#: getAssertionStackDepth :: Query Int
getAssertionStackDepth: Query[int] = withState(lambda state: len(state.levels))  #135 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def push(n: int) -> Query[Unit]:  #138 (line in Coconut source)
    """
    push :: Int -> Query ()
    -- start levels of constraints that can be taken back together
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(withState)(_coconut_partial(_push, n))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(push)  #138 (line in Coconut source)


def _push(n: int, state: State) -> Unit:  #146 (line in Coconut source)
    consume((state.push() for _ in range(n)))  #147 (line in Coconut source)
    return ()  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #146 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def pop(n: int) -> Query[Unit]:  #151 (line in Coconut source)
    """
    pop :: Int -> Query ()
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(withState)(_coconut_partial(_pop, n))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pop)  #151 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _pop(n: int, state: State) -> Unit:  #158 (line in Coconut source)
    if n > len(state.levels):  #159 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"pop: there are only {len(state.levels)} levels, not {n}")  #160 (line in Coconut source)
    consume((state.pop() for _ in range(n)))  #161 (line in Coconut source)
    return ()  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pop)  #158 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #166 (line in Coconut source)

@do  #165 (line in Coconut source)
@_coconut_lazy_annotated  #166 (line in Coconut source)
async def inNewAssertionStack(m: Query[_coconut_typevar_A_2]) -> Query[_coconut_typevar_A_2]:  #166 (line in Coconut source)
    """
    inNewAssertionStack :: Query a -> Query a
    -- a query whose constraints are taken back at the end
    """  #170 (line in Coconut source)
    await push(1)  #171 (line in Coconut source)
    result = await m  #172 (line in Coconut source)
    await pop(1)  #173 (line in Coconut source)
    return pure(result)  #174 (line in Coconut source)



@do  #177 (line in Coconut source)
@_coconut_lazy_annotated  #178 (line in Coconut source)
async def caseSplit(  #178 (line in Coconut source)
    printing: bool,  #179 (line in Coconut source)
    cases: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Condition])]  #180 (line in Coconut source)
    ) -> Query[Maybe[(_coconut.typing.Tuple[str, SMTResult])]]:  #181 (line in Coconut source)
    """
    caseSplit :: Bool -> [(String, SBool)] -> Query (Maybe (String, SMTResult))
    -- look for a solution one case after another, and at last in none of them, which can be much
    --  easier for a solver; it can say how it's going
    """  #186 (line in Coconut source)
    return _first_case(printing, [*cases, ("Coverage", sNot(sOr((x for _, x in cases))))])  #187 (line in Coconut source)



@do  #190 (line in Coconut source)
@_coconut_lazy_annotated  #191 (line in Coconut source)
async def _first_case(  #191 (line in Coconut source)
    printing: bool,  #192 (line in Coconut source)
    cases: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Condition])]  #193 (line in Coconut source)
    ) -> Query[Maybe[(_coconut.typing.Tuple[str, SMTResult])]]:  #194 (line in Coconut source)
    if not cases:  #195 (line in Coconut source)
        return pure(nothing)  #196 (line in Coconut source)
    (name, x), *rest = cases  #197 (line in Coconut source)
    say = lambda text: putStrLn(f"Case {name}: {text}") if printing else pure(())  #198 (line in Coconut source)
    await io(say("Starting"))  #199 (line in Coconut source)
    await push(1)  #200 (line in Coconut source)
    await constrain(x)  #201 (line in Coconut source)
    answer = await checkSat  #202 (line in Coconut source)
    if answer == Unsat():  #203 (line in Coconut source)
        await io(say("Unsatisfiable"))  #204 (line in Coconut source)
        await pop(1)  #205 (line in Coconut source)
        return _first_case(printing, rest)  #206 (line in Coconut source)
    await io(say("Satisfiable" if answer == Sat() else "Unknown"))  #207 (line in Coconut source)
    result = await withState(  #208 (line in Coconut source)
        lambda state: resultOf(state, "sat" if answer == Sat() else "unknown"))  #209 (line in Coconut source)
    return pure(Just((name, result)))  #211 (line in Coconut source)


# Several variables at once:



_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #217 (line in Coconut source)

@_coconut_tco  #222 (line in Coconut source)
def create(tp: TypeForm[_coconut_typevar_A_3], name: _coconut.typing.Optional[str]=None) -> Query[_coconut_typevar_A_3]:  #217 (line in Coconut source)
    """
    create :: Queriable m a => QueryT m a
    -- new variables for everything in a type: a symbolic value, a tuple of them, or a data type
    --  whose fields they are
    """  #222 (line in Coconut source)
    origin, args = type_parts(tp)  #223 (line in Coconut source)
    if origin is SBV:  #224 (line in Coconut source)
        return T.cast(  #225 (line in Coconut source)
            T.Any, freshVar_(args[0]) if name is None else freshVar(args[0], name))  #226 (line in Coconut source)
    fields = (  #228 (line in Coconut source)
        {str(i): arg for i, arg in enumerate(args)} if origin is tuple  #229 (line in Coconut source)
        else field_types(origin, args, origin))  #230 (line in Coconut source)
    if not fields:  #232 (line in Coconut source)
        return _coconut_tail_call_of(error)(f"create: there are no symbolic values in {tp!r}")  #233 (line in Coconut source)
    return _coconut_tail_call_of(traverse(_coconut_partial(_create_field, name), list(fields.items())).__fmap__)(  #234 (line in Coconut source)
        tuple if origin is tuple else (lambda xs: origin(*xs)))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(create)  #217 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def _create_field(owner: _coconut.typing.Optional[str], field: (_coconut.typing.Tuple[str, T.Any])) -> Query[T.Any]:  #239 (line in Coconut source)
    return _coconut_tail_call_of(create)(field[1], None if owner is None else f"{owner}.{field[0]}")  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_create_field)  #239 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def project(x: T.Any) -> Query[T.Any]:  #243 (line in Coconut source)
    """
    project :: Queriable m a => a -> QueryT m (QueryResult a)
    -- what all of the symbolic values in something are in the solution
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(withState)(lambda state: _projected(_solution(state), x))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(project)  #243 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _projected(model: T.Any, x: T.Any) -> T.Any:  #251 (line in Coconut source)
    if (isinstance)(x, SBV):  #252 (line in Coconut source)
        return _coconut_tail_call_of(model.value)(x)  #252 (line in Coconut source)
    if (_coconut.isinstance)(x, list):  #253 (line in Coconut source)
        return [_projected(model, y) for y in x]  #253 (line in Coconut source)
    if type(x) is tuple:  #254 (line in Coconut source)
        return tuple((_projected(model, y) for y in x))  #254 (line in Coconut source)
    if (_coconut.isinstance)(x, tuple):  #254 (line in Coconut source)
        return _coconut_tail_call_of(type(x))(*(_projected(model, y) for y in x))  #254 (line in Coconut source)
    return x  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_projected)  #251 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def argumentType(func: T.Any) -> T.Any:  #260 (line in Coconut source)
    """The type of a function's first argument, which its annotation says."""  #261 (line in Coconut source)
    hints = T.get_type_hints(func)  #262 (line in Coconut source)
    name = next(iter(signature(func).parameters))  #263 (line in Coconut source)
    if name in hints:  #264 (line in Coconut source)
        return hints[name]  #264 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #264 (line in Coconut source)
        f"the parameter {name} needs an annotation that says what a state is")  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argumentType)  #260 (line in Coconut source)


__all__ = [  #269 (line in Coconut source)
    "argumentType",  #270 (line in Coconut source)
    "caseSplit",  #271 (line in Coconut source)
    "checkSat",  #272 (line in Coconut source)
    "checkSatAssuming",  #273 (line in Coconut source)
    "checkSatAssumingWithUnsatisfiableSet",  #274 (line in Coconut source)
    "CheckSatResult",  #275 (line in Coconut source)
    "constrain",  #276 (line in Coconut source)
    "create",  #277 (line in Coconut source)
    "ensureSat",  #278 (line in Coconut source)
    "freshVar",  #279 (line in Coconut source)
    "freshVar_",  #280 (line in Coconut source)
    "getAssertionStackDepth",  #281 (line in Coconut source)
    "getFunction",  #282 (line in Coconut source)
    "getModel",  #283 (line in Coconut source)
    "getSMTResult",  #284 (line in Coconut source)
    "getUnknownReason",  #285 (line in Coconut source)
    "getUnsatCore",  #286 (line in Coconut source)
    "getValue",  #287 (line in Coconut source)
    "inNewAssertionStack",  #288 (line in Coconut source)
    "io",  #289 (line in Coconut source)
    "namedConstraint",  #290 (line in Coconut source)
    "pop",  #291 (line in Coconut source)
    "project",  #292 (line in Coconut source)
    "push",  #293 (line in Coconut source)
    "Query",  #294 (line in Coconut source)
    "query",  #295 (line in Coconut source)
    "Sat",  #296 (line in Coconut source)
    "softConstrain",  #297 (line in Coconut source)
    "Unk",  #298 (line in Coconut source)
    "Unsat"]  #299 (line in Coconut source)
