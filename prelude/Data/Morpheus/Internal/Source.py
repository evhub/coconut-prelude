#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8e5f8005

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Data/Morpheus/Internal/Source.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Morpheus.Internal.Source: what modules in Coconut are made of, which
Data.Morpheus.Client.Generate and Data.Morpheus.Document write.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import json as _json  #6 (line in Coconut source)
import re as _re  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Data.List import nub  #11 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import BaseType  #12 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeList  #12 (line in Coconut source)
from prelude.Data.Morpheus.Internal.AST import TypeWrapper  #12 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Error import renderGQLErrors  #13 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Failure  #14 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import GQLResult  #14 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import Success  #14 (line in Coconut source)
from prelude.Data.Morpheus.Internal.Result import failed  #14 (line in Coconut source)


#: the names that it defines, and how
if TYPE_CHECKING:  #18 (line in Coconut source)
    Definition = _coconut.TypeAliasType("Definition", '(_coconut.typing.Tuple[_coconut.typing.Sequence[str], str])')  # type: _coconut.typing.TypeAlias  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    Definition = _coconut_type_alias('Definition', '(_coconut.typing.Tuple[_coconut.typing.Sequence[str], str])', _coconut.globals())  #18 (line in Coconut source)


#: modules, and names in them that could be needed
if TYPE_CHECKING:  #21 (line in Coconut source)
    Modules = _coconut.TypeAliasType("Modules", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[str]])]')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    Modules = _coconut_type_alias('Modules', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[str]])]', _coconut.globals())  #21 (line in Coconut source)



@_coconut_tco  #24 (line in Coconut source)
def moduleOf(  #24 (line in Coconut source)
    about: str,  #25 (line in Coconut source)
    modules: Modules,  #26 (line in Coconut source)
    scalars: T.Mapping[str, str],  #27 (line in Coconut source)
    found: _coconut.typing.Iterable[Definition]  #28 (line in Coconut source)
    ) -> GQLResult[str]:  #29 (line in Coconut source)
    """A module with some definitions (once each), which imports what they use."""  #30 (line in Coconut source)
    _coconut_where_definitions_0 = list(nub(found))  #40 (line in Coconut source)
    _coconut_where_body_0 = [text for _, text in _coconut_where_definitions_0]  #41 (line in Coconut source)
    _coconut_where_again_0 = [  #42 (line in Coconut source)
        name  #43 (line in Coconut source)
        for name, n in collectby(  #44 (line in Coconut source)
            ident,  #45 (line in Coconut source)
            (name for names, _ in _coconut_where_definitions_0 for name in names),  #46 (line in Coconut source)
            value_func=const(1),  #47 (line in Coconut source)
            reduce_func=(_coconut.operator.add)  #48 (line in Coconut source)
        ).items()  #49 (line in Coconut source)
        if n > 1]  #50 (line in Coconut source)


    if _coconut_where_again_0:  #32 (line in Coconut source)
        return _coconut_tail_call_of(failed)(f"there are a few types or constructors with the name {_coconut_where_again_0[0]}")  #32 (line in Coconut source)
    return _coconut_tail_call_of(Success)("\n\n\n".join([  #33 (line in Coconut source)
            "\n".join(  #34 (line in Coconut source)
                [f'"""{about}"""', "", *_imports([*modules, *_places(scalars)], _coconut_where_body_0)]),  #35 (line in Coconut source)
        *_coconut_where_body_0]) + "\n")  #38 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(moduleOf)  #24 (line in Coconut source)


def shownScalars(scalars: T.Mapping[str, str]) -> T.Mapping[str, str]:  #54 (line in Coconut source)
    """What's written for types that are from other modules, such as "data.time.Day"."""  #55 (line in Coconut source)
    return {  #56 (line in Coconut source)
        name: "ID" if name == "ID" and tp == "ID" else tp.rsplit(".", 1)[  #57 (line in Coconut source)
            -1  #58 (line in Coconut source)
        ] if _is_place(tp) else tp  #59 (line in Coconut source)
        for name, tp in scalars.items()}  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shownScalars)  #54 (line in Coconut source)


def _is_place(tp: str) -> bool:  #64 (line in Coconut source)
    return bool(_re.fullmatch(r"\w+(\.\w+)+", tp))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_place)  #64 (line in Coconut source)


def _places(scalars: T.Mapping[str, str]) -> Modules:  #67 (line in Coconut source)
    return (sorted)(collectby(  #68 (line in Coconut source)
        _coconut.operator.itemgetter((0)),  #69 (line in Coconut source)
        (tp.rsplit(".", 1) for tp in scalars.values() if _is_place(tp)),  #70 (line in Coconut source)
        value_func=(_coconut.operator.itemgetter((1)))  #71 (line in Coconut source)
        ).items())  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_places)  #67 (line in Coconut source)


def _imports(modules: Modules, body: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[str]:  #75 (line in Coconut source)
    return [  #76 (line in Coconut source)
        "import typing as T\n" if module == "typing"  #77 (line in Coconut source)
        else f"from {module} import {', '.join(used)}" if sum(_coconut.map(len, used)) < 50  #78 (line in Coconut source)
        else f"from {module} import (\n" + "".join(  #79 (line in Coconut source)
            [f"    {_coconut_comp_name},\n" for _coconut_comp_name in used]  #80 (line in Coconut source)
        ) + ")"  #81 (line in Coconut source)
        for module, names in modules  #82 (line in Coconut source)
        for used in [[  #83 (line in Coconut source)
            name  #84 (line in Coconut source)
            for name in names  #85 (line in Coconut source)
            if any((_re.search(fr'(?<![\w."]){name}(?![\w"=])', text) for text in body))],]  #86 (line in Coconut source)
        if used]  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_imports)  #75 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    def annotated(wrapper: TypeWrapper, shown: str) -> str:  #92 (line in Coconut source)
        """A type with its wrappers, from what's written for the type in them."""  #92 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #92 (line in Coconut source)
            if _coconut.isinstance(wrapper, _coconut.unhandled_data_type(TypeList, 2)[0] or TypeList) or _coconut.isinstance(wrapper, _coconut.unhandled_data_type(BaseType, 1)[0] or BaseType):  #92 (line in Coconut source)
                pass  #92 (line in Coconut source)
            else:  #92 (line in Coconut source)
                _coconut.match_must_be_total(wrapper)  #92 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, TypeList, 'TypeList', 2)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, BaseType, 'BaseType', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
        if _coconut.isinstance(wrapper, TypeList):  #95 (line in Coconut source)
            elem = _coconut.data_fields_tuple(_coconut.fields_of(TypeList)(wrapper))[0]  #95 (line in Coconut source)
            _coconut_case_required_0 = _coconut.data_fields_tuple(_coconut.fields_of(TypeList)(wrapper))[1]  #95 (line in Coconut source)
            _coconut_where_inside_0 = annotated(elem, shown)  #100 (line in Coconut source)
            return ((f"({_coconut_where_inside_0})" if _coconut_where_inside_0.endswith("?") else _coconut_where_inside_0)  #96 (line in Coconut source)
                + "[]"  #97 (line in Coconut source)
                + ("" if _coconut_case_required_0 else "?"))  #98 (line in Coconut source)

        if _coconut.isinstance(wrapper, BaseType):  #101 (line in Coconut source)
            _coconut_case_required_1 = _coconut.data_fields_tuple(_coconut.fields_of(BaseType)(wrapper))[0]  #101 (line in Coconut source)
            return shown + ("" if _coconut_case_required_1 else "?")  #101 (line in Coconut source)


        raise _coconut.NotImplementedError  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    @_coconut_match_params('1 wrapper, shown', {"wrapper": 'TypeWrapper', "shown": 'str', "return": 'str'})  #92 (line in Coconut source)
    def annotated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)
        """A type with its wrappers, from what's written for the type in them."""  #92 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
        if not _coconut_match_check_0:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("shown" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #95 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("shown")  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, TypeList if TYPE_CHECKING or _coconut_type(TypeList) is _coconut_type else _coconut_checkable(TypeList)):  #95 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, TypeList, 'TypeList', 2)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_1  #95 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #95 (line in Coconut source)
                        _coconut_match_set_name_elem = _coconut_match_temp_2[0]  #95 (line in Coconut source)
                        _coconut_match_set_name_required = _coconut_match_temp_2[1]  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_0 = True  #95 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #95 (line in Coconut source)
                        _coconut_match_check_0 = None  #95 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, TypeList, 'TypeList', 2, ())  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                elem = _coconut_match_set_name_elem  #95 (line in Coconut source)
                required = _coconut_match_set_name_required  #95 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #95 (line in Coconut source)

                _coconut_where_inside_0 = annotated(elem, shown)  #100 (line in Coconut source)
                return ((f"({_coconut_where_inside_0})" if _coconut_where_inside_0.endswith("?") else _coconut_where_inside_0)  #96 (line in Coconut source)
                    + "[]"  #97 (line in Coconut source)
                    + ("" if required else "?"))  #98 (line in Coconut source)


        if not _coconut_match_check_0:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("shown" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #101 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("shown")  #101 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, BaseType if TYPE_CHECKING or _coconut_type(BaseType) is _coconut_type else _coconut_checkable(BaseType)):  #101 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, BaseType, 'BaseType', 1)  # type: _coconut_matched_fields  #101 (line in Coconut source)
                    _coconut_match_set_name_shown = _coconut_match_temp_4  #101 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #101 (line in Coconut source)
                        _coconut_match_set_name_required = _coconut_match_temp_5[0]  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_0 = True  #101 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #101 (line in Coconut source)
                        _coconut_match_check_0 = None  #101 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, BaseType, 'BaseType', 1, ())  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                required = _coconut_match_set_name_required  #101 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #101 (line in Coconut source)

                return shown + ("" if required else "?")  #101 (line in Coconut source)



        if not _coconut_match_check_0:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def annotated', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #92 (line in Coconut source)




def capital(name: str) -> str:  #104 (line in Coconut source)
    return name[:1].upper() + name[1:]  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capital)  #104 (line in Coconut source)


def tupled(items: _coconut.typing.Iterable[str]) -> str:  #107 (line in Coconut source)
    """The source of a tuple, of its items' source."""  #108 (line in Coconut source)
    _coconut_where_shown_0 = list(items)  #110 (line in Coconut source)


    return (f"({', '.join(_coconut_where_shown_0)}{(',' if len(_coconut_where_shown_0) == 1 else '')})")  #109 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tupled)  #107 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def quotedText(text: str) -> str:  #113 (line in Coconut source)
    return _coconut_tail_call_of(_json.dumps)(text, ensure_ascii=False)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quotedText)  #113 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def longText(text: str) -> str:  #116 (line in Coconut source)
    """The source of a text, over lines if it has any."""  #117 (line in Coconut source)
    _coconut_where_escaped_0 = text.replace("\\", "\\\\")  #126 (line in Coconut source)


    if "\n" not in text:  #119 (line in Coconut source)
        return _coconut_tail_call_of(quotedText)(text)  #119 (line in Coconut source)
    return '"""' + (  #120 (line in Coconut source)
            _coconut_where_escaped_0.replace('"', '\\"')  #121 (line in Coconut source)
            if '"""' in text or text.endswith('"')  #122 (line in Coconut source)
            else  #123 (line in Coconut source)
        _coconut_where_escaped_0) + '"""'  #124 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(longText)  #116 (line in Coconut source)


def listed(fields: _coconut.typing.Sequence[str]) -> str:  #129 (line in Coconut source)
    """What's in parentheses after a data type's name, or after a decorator's."""  #130 (line in Coconut source)
    return (  #131 (line in Coconut source)
        "" if not fields  #132 (line in Coconut source)
        else f"({', '.join(fields)})" if sum(_coconut.map(len, fields)) < 60  #133 (line in Coconut source)
        else "(\n" + "".join([f"    {x},\n" for x in fields]) + ")")  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listed)  #129 (line in Coconut source)


def writeModule(to: str, found: GQLResult[str]) -> Unit:  #138 (line in Coconut source)
    """Writes a module that was made, and shows any warnings; or raises the errors."""  #139 (line in Coconut source)
    _coconut_case_match_to_0 = found  #140 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #141 (line in Coconut source)
    if TYPE_CHECKING:  #141 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #141 (line in Coconut source)
        _coconut_match_set_name_text = _coconut.unmatched  #141 (line in Coconut source)
        _coconut_match_set_name_warnings = _coconut.unmatched  #141 (line in Coconut source)
        text = _coconut.unmatched  #141 (line in Coconut source)
        warnings = _coconut.unmatched  #141 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #141 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Success, 'Success', 2)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #141 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_6[0]  #141 (line in Coconut source)
            _coconut_match_set_name_warnings = _coconut_match_temp_6[1]  #141 (line in Coconut source)
            _coconut_case_match_check_0 = True  #141 (line in Coconut source)
    if _coconut_case_match_check_0:  #141 (line in Coconut source)
        text = _coconut_match_set_name_text  #141 (line in Coconut source)
        warnings = _coconut_match_set_name_warnings  #141 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
        if TYPE_CHECKING:  #141 (line in Coconut source)
            assert _coconut.isinstance(found, Success)  #141 (line in Coconut source)
        consume(map(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.message) if TYPE_CHECKING else _coconut.operator.attrgetter("message")), (print, 0, False)), warnings))  #142 (line in Coconut source)
        with open(to, "w", encoding="utf-8") as file:  #143 (line in Coconut source)
            file.write(text)  #144 (line in Coconut source)
    else:  #145 (line in Coconut source)
        if TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #145 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut.unmatched  #145 (line in Coconut source)
            errors = _coconut.unmatched  #145 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Failure if TYPE_CHECKING or _coconut_type(Failure) is _coconut_type else _coconut_checkable(Failure)):  #145 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_0, Failure, 'Failure', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #145 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_7[0]  #145 (line in Coconut source)
                _coconut_case_match_check_0 = True  #145 (line in Coconut source)
        if _coconut_case_match_check_0:  #145 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #145 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #145 (line in Coconut source)
            raise ValueError(renderGQLErrors(errors))  #146 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #140 (line in Coconut source)
            if TYPE_CHECKING:  #140 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #140 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Success, 2)[0] or Success) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Failure, 1)[0] or Failure):  #140 (line in Coconut source)
                    _coconut.match_already_handled()  #140 (line in Coconut source)
                else:  #140 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #140 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #140 (line in Coconut source)
                assert not _coconut.isinstance(found, (_coconut.unhandled_data_type(Success, 2)[0] or Success, _coconut.unhandled_data_type(Failure, 1)[0] or Failure))  #140 (line in Coconut source)

    return ()  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeModule)  #138 (line in Coconut source)


def sourceOf(path: str) -> bytes:  #150 (line in Coconut source)
    with open(path, "rb") as file:  #151 (line in Coconut source)
        return file.read()  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sourceOf)  #150 (line in Coconut source)


__all__ = [  #155 (line in Coconut source)
    "annotated",  #156 (line in Coconut source)
    "capital",  #157 (line in Coconut source)
    "Definition",  #158 (line in Coconut source)
    "listed",  #159 (line in Coconut source)
    "longText",  #160 (line in Coconut source)
    "moduleOf",  #161 (line in Coconut source)
    "Modules",  #162 (line in Coconut source)
    "quotedText",  #163 (line in Coconut source)
    "shownScalars",  #164 (line in Coconut source)
    "sourceOf",  #165 (line in Coconut source)
    "tupled",  #166 (line in Coconut source)
    "writeModule"]  #167 (line in Coconut source)
