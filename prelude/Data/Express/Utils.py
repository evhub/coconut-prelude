#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeeb136b8

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Express/Utils.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Express.Utils: the types of expressions, in Haskell's order, and how
operators and the names of variables are written.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from collections.abc import Callable as _abc_Callable  #7 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #7 (line in Coconut source)
from collections.abc import Sequence as _Sequence  #7 (line in Coconut source)
from collections.abc import Set as _Set  #7 (line in Coconut source)

from prelude.Data.Typeable import _Callable  #14 (line in Coconut source)
from prelude.Data.Typeable import _matches  #14 (line in Coconut source)
from prelude.Data.Typeable import TypeRep  #14 (line in Coconut source)
from prelude.Data.Typeable import mkFunTy  #14 (line in Coconut source)
from prelude.Data.Typeable import typeRep  #14 (line in Coconut source)
from prelude.Data.Typeable import typeRepTyCon  #14 (line in Coconut source)


# Types:


@_coconut_tco  #27 (line in Coconut source)
def asTypeRep(tp: T.Any) -> TypeRep:  #27 (line in Coconut source)
    if (isinstance)(tp, TypeRep):  #27 (line in Coconut source)
        return tp  #27 (line in Coconut source)
    return _coconut_tail_call_of(typeRep)(tp)  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asTypeRep)  #27 (line in Coconut source)


def isFunTy(t: TypeRep) -> bool:  #30 (line in Coconut source)
    """
    isFunTy :: TypeRep -> Bool
    """  #33 (line in Coconut source)
    return t.tycon is _Callable  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isFunTy)  #30 (line in Coconut source)


def argumentTy(t: TypeRep) -> TypeRep:  #37 (line in Coconut source)
    return t.args[0]  #37 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argumentTy)  #37 (line in Coconut source)


def resultTy(t: TypeRep) -> TypeRep:  #40 (line in Coconut source)
    return t.args[1]  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultTy)  #40 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def finalResultTy(t: TypeRep) -> TypeRep:  #43 (line in Coconut source)
    """
    finalResultTy :: TypeRep -> TypeRep
    -- what a function gives once it has all of its arguments
    """  #47 (line in Coconut source)
    while True:  #43 (line in Coconut source)
        if isFunTy(t):  #48 (line in Coconut source)
            try:  #48 (line in Coconut source)
                _coconut_tre_check_0 = finalResultTy is _coconut_recursive_func_0  #48 (line in Coconut source)
            except _coconut.NameError:  #48 (line in Coconut source)
                _coconut_tre_check_0 = False  #48 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #48 (line in Coconut source)
                (t,) = (resultTy(t),)  #48 (line in Coconut source)
                continue  #48 (line in Coconut source)
            else:  #48 (line in Coconut source)
                return _coconut_tail_call_of(finalResultTy)(resultTy(t))  #48 (line in Coconut source)
        return t  #48 (line in Coconut source)
        return None  #43 (line in Coconut source)


_coconut_recursive_func_0 = finalResultTy  #43 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(finalResultTy)  #43 (line in Coconut source)


def isListTy(t: TypeRep) -> bool:  #51 (line in Coconut source)
    return t.tycon is list  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isListTy)  #51 (line in Coconut source)


def countListTy(t: TypeRep) -> int:  #54 (line in Coconut source)
    return 1 + countListTy(t.args[0]) if isListTy(t) else 0  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countListTy)  #54 (line in Coconut source)


boolTy: TypeRep = typeRep(bool)  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


def tyArity(t: TypeRep) -> int:  #60 (line in Coconut source)
    """
    tyArity :: TypeRep -> Int
    -- how many arguments a type's values take
    """  #64 (line in Coconut source)
    return 1 + tyArity(resultTy(t)) if isFunTy(t) else 0  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tyArity)  #60 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def mkComparisonTy(t: TypeRep) -> TypeRep:  #68 (line in Coconut source)
    """
    mkComparisonTy :: TypeRep -> TypeRep
    -- a -> a -> Bool
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of((mkFunTy))(t, ((mkFunTy)(t, boolTy)))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkComparisonTy)  #68 (line in Coconut source)


@memoize(2**10)  #76 (line in Coconut source)
@_coconut_lazy_annotated  #77 (line in Coconut source)
def typeKey(t: TypeRep) -> T.Tuple[T.Any, ...]:  #77 (line in Coconut source)
    """
    What sorts types as Haskell's compareTy does: functions of more arguments
    after those of fewer, and then by their names. Equal types have equal keys.
    """  #81 (line in Coconut source)
    return (  #82 (line in Coconut source)
        tyArity(t),  #83 (line in Coconut source)
        len(t.args),  #84 (line in Coconut source)
        typeRepTyCon(t).tyConName,  #85 (line in Coconut source)
        tuple(map(typeKey, t.args)),  #86 (line in Coconut source)
        id(t.tycon))  #87 (line in Coconut source)



def typesIn(types: _coconut.typing.Iterable[TypeRep]) -> _coconut.typing.Sequence[TypeRep]:  #91 (line in Coconut source)
    """
    typesInList :: [TypeRep] -> [TypeRep]
    -- these types and those in them, each once, in order
    """  #95 (line in Coconut source)
    return (  #96 (line in Coconut source)
        (sorted)(  #101 (line in Coconut source)
        (dict.fromkeys)(  #100 (line in Coconut source)
        (flatten)(  #99 (line in Coconut source)
        (map)(_parts, types))),  #98 (line in Coconut source)
        key=typeKey))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(typesIn)  #91 (line in Coconut source)


def _parts(t: TypeRep) -> _coconut.typing.Sequence[TypeRep]:  #105 (line in Coconut source)
    return [t, *((flatten)((map)(_parts, t.args)))]  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #105 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def appliedTy(fun: TypeRep, arg: TypeRep) -> _coconut.typing.Optional[TypeRep]:  #108 (line in Coconut source)
    """The type of a function's result, or None if it doesn't take this type."""  #109 (line in Coconut source)
    if isFunTy(fun) and (_matches)(arg, argumentTy(fun)):  #110 (line in Coconut source)
        return _coconut_tail_call_of(resultTy)(fun)  #110 (line in Coconut source)
    return None  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appliedTy)  #108 (line in Coconut source)


if TYPE_CHECKING:  #113 (line in Coconut source)
    def typeFromRep(t: TypeRep) -> T.Any:  #113 (line in Coconut source)
        """
    The type that a TypeRep stands for, as an annotation: typeFromRep(typeRep(tp))
    is the same type as tp.
    """  #113 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #113 (line in Coconut source)
            if _coconut.isinstance(t, _coconut.unhandled_data_type(TypeRep, 2)[0] or TypeRep):  #113 (line in Coconut source)
                pass  #113 (line in Coconut source)
            else:  #113 (line in Coconut source)
                _coconut.match_must_be_total(t)  #113 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #125 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep) and _coconut.bool():  #119 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[1]  #119 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #119 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #119 (line in Coconut source)
            _coconut_case_tycon_0 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[0]  #119 (line in Coconut source)
            _coconut_case_arg_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #119 (line in Coconut source)
            res = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #119 (line in Coconut source)
            if _coconut_case_tycon_0 is _Callable:  #119 (line in Coconut source)
                return _abc_Callable[[typeFromRep(_coconut_case_arg_0),], typeFromRep(res)]  #120 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep) and _coconut.bool():  #121 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[1]  #121 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #121 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #121 (line in Coconut source)
            _coconut_case_tycon_1 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[0]  #121 (line in Coconut source)
            _coconut_case_arg_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #121 (line in Coconut source)
            if _coconut_case_tycon_1 is list:  #121 (line in Coconut source)
                return _Sequence[typeFromRep(_coconut_case_arg_1)]  #121 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep) and _coconut.bool():  #122 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[1]  #122 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #122 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 0  #122 (line in Coconut source)
            _coconut_case_tycon_2 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[0]  #122 (line in Coconut source)
            if _coconut_case_tycon_2 is tuple:  #122 (line in Coconut source)
                _coconut_type_expr_0 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[()])  #122 (line in Coconut source)
                return _coconut.Annotated['(_coconut.tuple[()])', _coconut_type_expr_0]  #122 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep) and _coconut.bool():  #123 (line in Coconut source)
            _coconut_case_tycon_3 = _coconut_sentinel  #123 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[1]  #123 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #123 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #123 (line in Coconut source)
            k = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #123 (line in Coconut source)
            v = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #123 (line in Coconut source)
            if _coconut_case_tycon_3 is dict:  #123 (line in Coconut source)
                return _Mapping[typeFromRep(k), typeFromRep(v)]  #124 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep) and _coconut.bool():  #125 (line in Coconut source)
            _coconut_case_tycon_4 = _coconut_sentinel  #125 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[1]  #125 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #125 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 1  #125 (line in Coconut source)
            _coconut_case_arg_2 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #125 (line in Coconut source)
            if _coconut_case_tycon_4 is frozenset:  #125 (line in Coconut source)
                return _Set[typeFromRep(_coconut_case_arg_2)]  #125 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep) and _coconut.bool():  #126 (line in Coconut source)
            _coconut_case_tycon_5 = _coconut_sentinel  #126 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[1]  #126 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #126 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 0  #126 (line in Coconut source)
            return _coconut_case_tycon_5  #126 (line in Coconut source)
        if _coconut.isinstance(t, TypeRep):  #127 (line in Coconut source)
            args = _coconut_sentinel  #127 (line in Coconut source)
            _coconut_case_tycon_6 = _coconut.data_fields_tuple(_coconut.fields_of(TypeRep)(t))[0]  #127 (line in Coconut source)
            return _coconut_case_tycon_6[tuple(map(typeFromRep, args))]  #127 (line in Coconut source)


        # Operators:


        #: the precedence of Haskell's operators
        raise _coconut.NotImplementedError  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    @_coconut_match_params('1 t', {"t": 'TypeRep', "return": 'T.Any'})  #113 (line in Coconut source)
    def typeFromRep(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
        """
    The type that a TypeRep stands for, as an annotation: typeFromRep(typeRep(tp))
    is the same type as tp.
    """  #113 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #113 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
        if not TYPE_CHECKING:  #113 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #113 (line in Coconut source)
        if not _coconut_match_check_0:  #119 (line in Coconut source)
            if not TYPE_CHECKING:  #119 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))) if _coconut_match_args_len == 1 else False  #119 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #119 (line in Coconut source)
                if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #119 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #119 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, TypeRep, 'TypeRep', 2)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #119 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_0[0]  #119 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_0[1]  #119 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #119 (line in Coconut source)
                                _coconut_match_set_name_arg = _coconut_match_temp_2[0]  #119 (line in Coconut source)
                                _coconut_match_set_name_res = _coconut_match_temp_2[1]  #119 (line in Coconut source)
                                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                                    _coconut_match_check_0 = True  #119 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #119 (line in Coconut source)
                            _coconut_match_check_0 = None  #119 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, TypeRep, 'TypeRep', 2, ())  #119 (line in Coconut source)
                if _coconut_match_check_0:  #119 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #119 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #119 (line in Coconut source)
                    res = _coconut_match_set_name_res  #119 (line in Coconut source)
                    if tycon is _Callable:  #119 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #119 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TypeRep(tycon, (arg, res)) if tycon is _Callable)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)

                        return _abc_Callable[[typeFromRep(arg),], typeFromRep(res)]  #120 (line in Coconut source)
                    else:  #119 (line in Coconut source)
                        _coconut_match_check_0 = False  #119 (line in Coconut source)
                        if not TYPE_CHECKING:  #119 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))) if _coconut_match_args_len == 1 else False  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #121 (line in Coconut source)
                if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #121 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #121 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, TypeRep, 'TypeRep', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_3 else _coconut_match_temp_3  # type: _coconut_matched_fields  #121 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #121 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_4[0]  #121 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_4[1]  #121 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 1):  #121 (line in Coconut source)
                                _coconut_match_set_name_arg = _coconut_match_temp_5[0]  #121 (line in Coconut source)
                                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                                    _coconut_match_check_0 = True  #121 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #121 (line in Coconut source)
                            _coconut_match_check_0 = None  #121 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, TypeRep, 'TypeRep', 2, ())  #121 (line in Coconut source)
                if _coconut_match_check_0:  #121 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #121 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #121 (line in Coconut source)
                    if tycon is list:  #121 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #121 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TypeRep(tycon, (arg,)) if tycon is list)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)

                        return _Sequence[typeFromRep(arg)]  #121 (line in Coconut source)
                    else:  #121 (line in Coconut source)
                        _coconut_match_check_0 = False  #121 (line in Coconut source)
                        if not TYPE_CHECKING:  #121 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))) if _coconut_match_args_len == 1 else False  #121 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #122 (line in Coconut source)
                if _coconut_match_args_len == 1:  #122 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0]  #122 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #122 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, TypeRep, 'TypeRep', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #122 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #122 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_7[0]  #122 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[1]  #122 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 0):  #122 (line in Coconut source)
                                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                                    _coconut_match_check_0 = True  #122 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #122 (line in Coconut source)
                            _coconut_match_check_0 = None  #122 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, TypeRep, 'TypeRep', 2, ())  #122 (line in Coconut source)
                if _coconut_match_check_0:  #122 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #122 (line in Coconut source)
                    if tycon is tuple:  #122 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #122 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TypeRep(tycon, ()) if tycon is tuple)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #122 (line in Coconut source)

                        _coconut_type_expr_0 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[()])  #122 (line in Coconut source)
                        return _coconut.Annotated['(_coconut.tuple[()])', _coconut_type_expr_0]  #122 (line in Coconut source)
                    else:  #122 (line in Coconut source)
                        _coconut_match_check_0 = False  #122 (line in Coconut source)
                        if not TYPE_CHECKING:  #122 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))) if _coconut_match_args_len == 1 else False  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #123 (line in Coconut source)
                if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #123 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #123 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, TypeRep, 'TypeRep', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_9 else _coconut_match_temp_9  # type: _coconut_matched_fields  #123 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #123 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_10[0]  #123 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_temp_10[1]  #123 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2):  #123 (line in Coconut source)
                                _coconut_match_set_name_k = _coconut_match_temp_11[0]  #123 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_11[1]  #123 (line in Coconut source)
                                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                                    _coconut_match_check_0 = True  #123 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #123 (line in Coconut source)
                            _coconut_match_check_0 = None  #123 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_9, TypeRep, 'TypeRep', 2, ())  #123 (line in Coconut source)
                if _coconut_match_check_0:  #123 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #123 (line in Coconut source)
                    k = _coconut_match_set_name_k  #123 (line in Coconut source)
                    v = _coconut_match_set_name_v  #123 (line in Coconut source)
                    if tycon is dict:  #123 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #123 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TypeRep(tycon, (k, v)) if tycon is dict)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #123 (line in Coconut source)

                        return _Mapping[typeFromRep(k), typeFromRep(v)]  #124 (line in Coconut source)
                    else:  #123 (line in Coconut source)
                        _coconut_match_check_0 = False  #123 (line in Coconut source)
                        if not TYPE_CHECKING:  #123 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))) if _coconut_match_args_len == 1 else False  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #125 (line in Coconut source)
                if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #125 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #125 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, TypeRep, 'TypeRep', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_12 else _coconut_match_temp_12  # type: _coconut_matched_fields  #125 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #125 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_13[0]  #125 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_13[1]  #125 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 1):  #125 (line in Coconut source)
                                _coconut_match_set_name_arg = _coconut_match_temp_14[0]  #125 (line in Coconut source)
                                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                                    _coconut_match_check_0 = True  #125 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #125 (line in Coconut source)
                            _coconut_match_check_0 = None  #125 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, TypeRep, 'TypeRep', 2, ())  #125 (line in Coconut source)
                if _coconut_match_check_0:  #125 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #125 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #125 (line in Coconut source)
                    if tycon is frozenset:  #125 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #125 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TypeRep(tycon, (arg,)) if tycon is frozenset)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #125 (line in Coconut source)

                        return _Set[typeFromRep(arg)]  #125 (line in Coconut source)
                    else:  #125 (line in Coconut source)
                        _coconut_match_check_0 = False  #125 (line in Coconut source)
                        if not TYPE_CHECKING:  #125 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))) if _coconut_match_args_len == 1 else False  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #126 (line in Coconut source)
                if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #126 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_15, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #126 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, TypeRep, 'TypeRep', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_15 else _coconut_match_temp_15  # type: _coconut_matched_fields  #126 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #126 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_16[0]  #126 (line in Coconut source)
                            _coconut_match_temp_17 = _coconut_match_temp_16[1]  #126 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 0):  #126 (line in Coconut source)
                                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                                    _coconut_match_check_0 = True  #126 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #126 (line in Coconut source)
                            _coconut_match_check_0 = None  #126 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, TypeRep, 'TypeRep', 2, ())  #126 (line in Coconut source)
                if _coconut_match_check_0:  #126 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #126 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #126 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(TypeRep(tycon, ()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #126 (line in Coconut source)

                    return tycon  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #127 (line in Coconut source)
                if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #127 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_18, TypeRep if TYPE_CHECKING or _coconut_type(TypeRep) is _coconut_type else _coconut_checkable(TypeRep))):  #127 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, TypeRep, 'TypeRep', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_18 else _coconut_match_temp_18  # type: _coconut_matched_fields  #127 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #127 (line in Coconut source)
                            _coconut_match_set_name_tycon = _coconut_match_temp_19[0]  #127 (line in Coconut source)
                            _coconut_match_set_name_args = _coconut_match_temp_19[1]  #127 (line in Coconut source)
                            if not _coconut_match_kwargs:  #127 (line in Coconut source)
                                _coconut_match_check_0 = True  #127 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #127 (line in Coconut source)
                            _coconut_match_check_0 = None  #127 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_18, TypeRep, 'TypeRep', 2, ())  #127 (line in Coconut source)
                if _coconut_match_check_0:  #127 (line in Coconut source)
                    tycon = _coconut_match_set_name_tycon  #127 (line in Coconut source)
                    args = _coconut_match_set_name_args  #127 (line in Coconut source)

                    return tycon[tuple(map(typeFromRep, args))]  #127 (line in Coconut source)







        if not _coconut_match_check_0:  #113 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def typeFromRep', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #113 (line in Coconut source)




_PRECEDENCES: T.Mapping[str, int] = {  #134 (line in Coconut source)
    " ": 10,  #135 (line in Coconut source)
    **dict.fromkeys(["!!", "."], 9),  #136 (line in Coconut source)
    **dict.fromkeys(["^", "^^", "**"], 8),  #137 (line in Coconut source)
    **dict.fromkeys(["*", "/", "%"], 7),  #138 (line in Coconut source)
    **dict.fromkeys(["+", "-"], 6),  #139 (line in Coconut source)
    **dict.fromkeys([":", "++", "\\"], 5),  #140 (line in Coconut source)
    **dict.fromkeys([">", "<", ">=", "<=", "==", "/=", "`elem`"], 4),  #141 (line in Coconut source)
    "&&": 3,  #142 (line in Coconut source)
    "||": 2,  #143 (line in Coconut source)
    **dict.fromkeys([">>=", ">>", ">=>", "<=<"], 1),  #144 (line in Coconut source)
    **dict.fromkeys(["$", "`seq`", "==>", "<==>"], 0)}  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def prec(op: str) -> int:  #149 (line in Coconut source)
    """
    prec :: String -> Int
    -- an operator's precedence: 10 for a space, which applies functions, and
    --  9 for any that isn't known
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(_PRECEDENCES.get)(op, 9)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prec)  #149 (line in Coconut source)


def isInfix(s: str) -> bool:  #158 (line in Coconut source)
    """
    isInfix :: String -> Bool
    -- whether a name is an operator's, such as + or `div`
    """  #162 (line in Coconut source)
    return s != "" and s[0] not in "()'\"[_" and not s[0].isalnum()  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInfix)  #158 (line in Coconut source)


def isPrefix(s: str) -> bool:  #166 (line in Coconut source)
    return not isInfix(s)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPrefix)  #166 (line in Coconut source)


def atomic(s: str) -> bool:  #169 (line in Coconut source)
    """
    atomic :: String -> Bool
    -- whether what stands for a value never needs parentheses
    """  #173 (line in Coconut source)
    return not any((c.isspace() for c in s)) or s[0] + s[-1] in ("''", '""', "[]", "()")  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomic)  #169 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def isNegativeLiteral(s: str) -> bool:  #177 (line in Coconut source)
    """
    isNegativeLiteral :: String -> Bool
    """  #180 (line in Coconut source)
    if TYPE_CHECKING:  #181 (line in Coconut source)
        return len(s) > 1 and s[0] == "-" and s[1:].isdigit()  #181 (line in Coconut source)
    else:  #181 (line in Coconut source)
        _coconut_tail_operand_0 = len(s) > 1  #181 (line in Coconut source)
        if not _coconut_tail_operand_0:  #181 (line in Coconut source)
            return _coconut_tail_operand_0  #181 (line in Coconut source)
        _coconut_tail_operand_0 = s[0] == "-"  #181 (line in Coconut source)
        if not _coconut_tail_operand_0:  #181 (line in Coconut source)
            return _coconut_tail_operand_0  #181 (line in Coconut source)
        return _coconut_tail_call_of(s[1:].isdigit)()  #181 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isNegativeLiteral)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def isInfixedPrefix(s: str) -> bool:  #184 (line in Coconut source)
    """
    isInfixedPrefix :: String -> Bool
    -- whether a function is written as an operator: `div`
    """  #188 (line in Coconut source)
    if TYPE_CHECKING:  #189 (line in Coconut source)
        return atomic(s) and s.startswith("`") and s.endswith("`")  #189 (line in Coconut source)
    else:  #189 (line in Coconut source)
        _coconut_tail_operand_1 = atomic(s)  #189 (line in Coconut source)
        if not _coconut_tail_operand_1:  #189 (line in Coconut source)
            return _coconut_tail_operand_1  #189 (line in Coconut source)
        _coconut_tail_operand_1 = s.startswith("`")  #189 (line in Coconut source)
        if not _coconut_tail_operand_1:  #189 (line in Coconut source)
            return _coconut_tail_operand_1  #189 (line in Coconut source)
        return _coconut_tail_call_of(s.endswith)("`")  #189 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isInfixedPrefix)  #184 (line in Coconut source)


def toPrefix(s: str) -> str:  #192 (line in Coconut source)
    """
    toPrefix :: String -> String
    -- toPrefix("+") == "(+)", and toPrefix("`div`") == "div"
    """  #196 (line in Coconut source)
    return s[1:-1] if s.startswith("`") else "(" + s + ")"  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toPrefix)  #192 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def outernmostPrec(s: str) -> _coconut.typing.Optional[int]:  #200 (line in Coconut source)
    """
    outernmostPrec :: String -> Maybe Int
    -- the precedence of a shown value such as 1 % 2, if it's an operator's
    """  #204 (line in Coconut source)
    _coconut_where_parts_0 = s.split()  #206 (line in Coconut source)


    # Names of variables:


    if len(_coconut_where_parts_0) == 3 and isInfix(_coconut_where_parts_0[1]):  #205 (line in Coconut source)
        return _coconut_tail_call_of(prec)(_coconut_where_parts_0[1])  #205 (line in Coconut source)
    return None  #205 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(outernmostPrec)  #200 (line in Coconut source)


def variableNamesFromTemplate(name: str) -> _coconut.typing.Iterable[str]:  #212 (line in Coconut source)
    """
    variableNamesFromTemplate :: String -> [String]
    -- names that go with one, without an end: x, y, z, x', y', … for x, and
    --  xs, ys, zs, xs', … for xs
    """  #217 (line in Coconut source)
    _coconut_where_start_0 = _first_names(name)  #222 (line in Coconut source)


    return (flatten)((map)(lambda n: [s + "'" * n for s in _coconut_where_start_0], count())) if _coconut_where_start_0 else (  #218 (line in Coconut source)
        (map)(lambda n: name[:-1] + str(n), count(int(name[-1]))) if name[-1].isdigit()  #219 (line in Coconut source)
        else _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [name,], lambda: ((map)(lambda n: name + str(n), count(1)))))))  #220 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(variableNamesFromTemplate)  #212 (line in Coconut source)


if TYPE_CHECKING:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def _first_names(name: str) -> _coconut.typing.Sequence[str]:  #225 (line in Coconut source)
        """The names before the first with a prime, or () if numbers tell them apart instead."""  #225 (line in Coconut source)

        if name == "":  #228 (line in Coconut source)
            return _first_names("x")  #228 (line in Coconut source)
        if name == "xy":  #229 (line in Coconut source)
            return ["xy", "zw"]  #229 (line in Coconut source)
        if name == "xyz":  #230 (line in Coconut source)
            return ["xyz", "uvw"]  #230 (line in Coconut source)
        if name[-1].isdigit() or name in ("y", "z"):  #231 (line in Coconut source)
            return ()  #231 (line in Coconut source)
        if len(name) == 1 and "a" <= name <= "x":  #232 (line in Coconut source)
            return [chr(ord(name) + n) for n in range(3)]  #233 (line in Coconut source)
        if name.endswith("s") and len(name) > 1:  #235 (line in Coconut source)
            return ([s + "s" for s in _first_names(name[:-1]) or _numbered(name[:-1])])  #236 (line in Coconut source)
        if len(name) == 2 and ord(name[1]) - ord(name[0]) == 1:  #238 (line in Coconut source)
            return [name, chr(ord(name[0]) + 2) + chr(ord(name[1]) + 2)]  #239 (line in Coconut source)
        return [name,]  #241 (line in Coconut source)


else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('0 name', {"name": 'str', "return": '_coconut.typing.Sequence[str]'})  #225 (line in Coconut source)
    def _first_names(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)
        """The names before the first with a prime, or () if numbers tell them apart instead."""  #225 (line in Coconut source)
        while True:  #225 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #225 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #225 (line in Coconut source)
            if not _coconut_match_check_1:  #228 (line in Coconut source)
                if _coconut_match_args_len == 1:  #228 (line in Coconut source)
                    if _coconut_match_args[0] == "":  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_1 = True  #228 (line in Coconut source)
                if _coconut_match_check_1:  #228 (line in Coconut source)

                    try:  #228 (line in Coconut source)
                        _coconut_tre_check_0 = _first_names is _coconut_recursive_func_1  #228 (line in Coconut source)
                    except _coconut.NameError:  #228 (line in Coconut source)
                        _coconut_tre_check_0 = False  #228 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #228 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = ("x",), {}  #228 (line in Coconut source)
                        continue  #228 (line in Coconut source)
                    else:  #228 (line in Coconut source)
                        return _coconut_tail_call_of(_first_names)("x")  #228 (line in Coconut source)


            if not _coconut_match_check_1:  #229 (line in Coconut source)
                if _coconut_match_args_len == 1:  #229 (line in Coconut source)
                    if _coconut_match_args[0] == "xy":  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_1 = True  #229 (line in Coconut source)
                if _coconut_match_check_1:  #229 (line in Coconut source)

                    return ["xy", "zw"]  #229 (line in Coconut source)

            if not _coconut_match_check_1:  #230 (line in Coconut source)
                if _coconut_match_args_len == 1:  #230 (line in Coconut source)
                    if _coconut_match_args[0] == "xyz":  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_1 = True  #230 (line in Coconut source)
                if _coconut_match_check_1:  #230 (line in Coconut source)

                    return ["xyz", "uvw"]  #230 (line in Coconut source)

            if not _coconut_match_check_1:  #231 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #231 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #231 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_20  #231 (line in Coconut source)
                    if not _coconut_match_kwargs:  #231 (line in Coconut source)
                        _coconut_match_check_1 = True  #231 (line in Coconut source)
                if _coconut_match_check_1:  #231 (line in Coconut source)
                    name = _coconut_match_set_name_name  #231 (line in Coconut source)
                    if name[-1].isdigit() or name in ("y", "z"):  #231 (line in Coconut source)

                        return ()  #231 (line in Coconut source)
                    else:  #231 (line in Coconut source)
                        _coconut_match_check_1 = False  #231 (line in Coconut source)

            if not _coconut_match_check_1:  #232 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #232 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #232 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_21  #232 (line in Coconut source)
                    if not _coconut_match_kwargs:  #232 (line in Coconut source)
                        _coconut_match_check_1 = True  #232 (line in Coconut source)
                if _coconut_match_check_1:  #232 (line in Coconut source)
                    name = _coconut_match_set_name_name  #232 (line in Coconut source)
                    if len(name) == 1 and "a" <= name <= "x":  #232 (line in Coconut source)

                        return [chr(ord(name) + n) for n in range(3)]  #233 (line in Coconut source)
                    else:  #232 (line in Coconut source)
                        _coconut_match_check_1 = False  #232 (line in Coconut source)

            if not _coconut_match_check_1:  #235 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #235 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #235 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_22  #235 (line in Coconut source)
                    if not _coconut_match_kwargs:  #235 (line in Coconut source)
                        _coconut_match_check_1 = True  #235 (line in Coconut source)
                if _coconut_match_check_1:  #235 (line in Coconut source)
                    name = _coconut_match_set_name_name  #235 (line in Coconut source)
                    if name.endswith("s") and len(name) > 1:  #235 (line in Coconut source)

                        return ([s + "s" for s in _first_names(name[:-1]) or _numbered(name[:-1])])  #236 (line in Coconut source)
                    else:  #235 (line in Coconut source)
                        _coconut_match_check_1 = False  #235 (line in Coconut source)

            if not _coconut_match_check_1:  #238 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #238 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #238 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_23  #238 (line in Coconut source)
                    if not _coconut_match_kwargs:  #238 (line in Coconut source)
                        _coconut_match_check_1 = True  #238 (line in Coconut source)
                if _coconut_match_check_1:  #238 (line in Coconut source)
                    name = _coconut_match_set_name_name  #238 (line in Coconut source)
                    if len(name) == 2 and ord(name[1]) - ord(name[0]) == 1:  #238 (line in Coconut source)

                        return [name, chr(ord(name[0]) + 2) + chr(ord(name[1]) + 2)]  #239 (line in Coconut source)
                    else:  #238 (line in Coconut source)
                        _coconut_match_check_1 = False  #238 (line in Coconut source)

            if not _coconut_match_check_1:  #241 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #241 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("name" in _coconut_match_kwargs)):  #241 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("name")  #241 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_24  #241 (line in Coconut source)
                    if not _coconut_match_kwargs:  #241 (line in Coconut source)
                        _coconut_match_check_1 = True  #241 (line in Coconut source)
                if _coconut_match_check_1:  #241 (line in Coconut source)
                    name = _coconut_match_set_name_name  #241 (line in Coconut source)

                    return [name,]  #241 (line in Coconut source)



            if _coconut_match_check_1 is False:  #225 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _first_names', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)
            return None  #225 (line in Coconut source)

    _coconut_recursive_func_1 = _first_names  #225 (line in Coconut source)



def _numbered(name: str) -> _coconut.typing.Sequence[str]:  #244 (line in Coconut source)
    return ([*_coconut_iter_getitem(variableNamesFromTemplate(name), _coconut.slice(None, 10)),])  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbered)  #244 (line in Coconut source)


__all__ = [  #249 (line in Coconut source)
    "appliedTy",  #250 (line in Coconut source)
    "argumentTy",  #251 (line in Coconut source)
    "asTypeRep",  #252 (line in Coconut source)
    "atomic",  #253 (line in Coconut source)
    "boolTy",  #254 (line in Coconut source)
    "countListTy",  #255 (line in Coconut source)
    "finalResultTy",  #256 (line in Coconut source)
    "isFunTy",  #257 (line in Coconut source)
    "isInfix",  #258 (line in Coconut source)
    "isInfixedPrefix",  #259 (line in Coconut source)
    "isListTy",  #260 (line in Coconut source)
    "isNegativeLiteral",  #261 (line in Coconut source)
    "isPrefix",  #262 (line in Coconut source)
    "mkComparisonTy",  #263 (line in Coconut source)
    "outernmostPrec",  #264 (line in Coconut source)
    "prec",  #265 (line in Coconut source)
    "resultTy",  #266 (line in Coconut source)
    "toPrefix",  #267 (line in Coconut source)
    "tyArity",  #268 (line in Coconut source)
    "typeFromRep",  #269 (line in Coconut source)
    "typeKey",  #270 (line in Coconut source)
    "typesIn",  #271 (line in Coconut source)
    "variableNamesFromTemplate"]  #272 (line in Coconut source)
