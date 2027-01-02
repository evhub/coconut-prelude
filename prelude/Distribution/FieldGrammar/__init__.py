#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3b82da0e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Distribution/FieldGrammar/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Distribution.FieldGrammar: descriptions of the fields that records have in
files, by which they're read and written.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from itertools import groupby  #7 (line in Coconut source)

from prelude.Distribution.FieldGrammar import Class as _Class  #9 (line in Coconut source)
from prelude.Distribution.FieldGrammar import Newtypes as _Newtypes  #10 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.FieldGrammar.Class")  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Class import *  # NOQA (re-exported)  #11 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #11 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Distribution.FieldGrammar.Newtypes")  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Newtypes import *  # NOQA (re-exported)  #12 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Parsec import Fields  #13 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Parsec import MkSection  #13 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Parsec import NamelessField  #13 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Parsec import parseFieldGrammar  #13 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Parsec import parseFieldGrammarCheckingStanzas  #13 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Parsec import runFieldParser  #13 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Parsec import runFieldParser_  #13 (line in Coconut source)
from prelude.Distribution.FieldGrammar.Pretty import prettyFieldGrammar  #22 (line in Coconut source)
from prelude.Distribution.Fields.Field import AnyField  #23 (line in Coconut source)
from prelude.Distribution.Fields.Field import Field  #23 (line in Coconut source)
from prelude.Distribution.Fields.Field import Section  #23 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def _grouped(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, NamelessField[T.Any]])]) -> Fields[T.Any]:  #26 (line in Coconut source)
    return _coconut_tail_call_of(collectby)(_coconut.operator.itemgetter((0)), pairs, _coconut.operator.itemgetter((1)))  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_grouped)  #26 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)

def partitionFields(  #30 (line in Coconut source)
    fields: _coconut.typing.Sequence[AnyField[_coconut_typevar_A_0]]) -> (  #31 (line in Coconut source)
    _coconut.typing.Tuple[Fields[_coconut_typevar_A_0], _coconut.typing.Sequence[_coconut.typing.Sequence[MkSection[_coconut_typevar_A_0]]]]):  #32 (line in Coconut source)
    """
    partitionFields :: [Field ann] -> (Fields ann, [[Section ann]])
    -- the fields by name, and the sections that have no fields between them
    """  #36 (line in Coconut source)
    return (  #37 (line in Coconut source)
        takeFields([f for f in fields if (isinstance)(f, Field)])[0], [  #38 (line in Coconut source)
            [T.cast(T.Any, MkSection)(*section) for section in run]  #40 (line in Coconut source)
            for is_section, run in groupby(fields, (_coconut_complex_partial(isinstance, {1: Section}, 2, ())))  #41 (line in Coconut source)
            if is_section])  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionFields)  #30 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #47 (line in Coconut source)

def takeFields(fields: _coconut.typing.Sequence[AnyField[_coconut_typevar_A_1]]) -> (_coconut.typing.Tuple[Fields[_coconut_typevar_A_1], _coconut.typing.Sequence[AnyField[_coconut_typevar_A_1]]]):  #47 (line in Coconut source)
    """
    takeFields :: [Field ann] -> (Fields ann, [Field ann])
    -- the fields before the first section, and everything from there on
    """  #51 (line in Coconut source)
    _coconut_where_first_0 = list(takewhile((_coconut_complex_partial(isinstance, {1: Field}, 2, ())), fields))  #59 (line in Coconut source)


    return (  #52 (line in Coconut source)
        _grouped(  #53 (line in Coconut source)
            ((field.name.name, NamelessField(field.name.ann, T.cast(T.Any, field).lines))  #54 (line in Coconut source)
            for field in _coconut_where_first_0)),  #55 (line in Coconut source)
        fields[len(_coconut_where_first_0):])  #57 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeFields)  #47 (line in Coconut source)


__all__ = [  #62 (line in Coconut source)
    "Fields",  #63 (line in Coconut source)
    "MkSection",  #64 (line in Coconut source)
    "NamelessField",  #65 (line in Coconut source)
    "parseFieldGrammar",  #66 (line in Coconut source)
    "parseFieldGrammarCheckingStanzas",  #67 (line in Coconut source)
    "partitionFields",  #68 (line in Coconut source)
    "prettyFieldGrammar",  #69 (line in Coconut source)
    "runFieldParser",  #70 (line in Coconut source)
    "runFieldParser_",  #71 (line in Coconut source)
    "takeFields"]  #72 (line in Coconut source)
__all__.extend(_Class.__all__)  # NOQA (re-exported; pyright reads this form)  #74 (line in Coconut source)
__all__.extend(_Newtypes.__all__)  # NOQA (re-exported; pyright reads this form)  #75 (line in Coconut source)
