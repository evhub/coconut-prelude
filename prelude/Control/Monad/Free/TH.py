#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4b1958cd

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Control/Monad/Free/TH.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Free.TH (the free package): the functions of a free monad's
instructions, from their types. (Haskell's need Template Haskell.)

    union Teletype[Next]:
        data GetLine(cont: str -> Next)
        data PutLine(line: str, next: Next)

    getLine, putLine = makeFree(Teletype)

    @do
    async def greet():
        name = await getLine
        return putLine(f"Hi, {name}!")

The rest of the program is what has the type of the last type parameter. A field
that's a function to it is given the instruction's result, and a function of the
others is what makes an instruction.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #21 (line in Coconut source)

from prelude.base.deriving import constructors_of  #23 (line in Coconut source)
from prelude.base.deriving import deriving  #23 (line in Coconut source)
from prelude.base.deriving import Functor  #23 (line in Coconut source)
from prelude.base.fields import Constant  #24 (line in Coconut source)
from prelude.base.fields import Element  #24 (line in Coconut source)
from prelude.base.fields import Result  #24 (line in Coconut source)
from prelude.base.fields import Shape  #24 (line in Coconut source)
from prelude.base.fields import shapes_of  #24 (line in Coconut source)
from prelude.base.instances import defines  #25 (line in Coconut source)
from prelude.Control.Monad.Free import liftF  #26 (line in Coconut source)


def makeFree(tp: T.Any, lift: _coconut.typing.Callable[[T.Any], T.Any]=liftF) -> T.Any:  #29 (line in Coconut source)
    """
    makeFree :: Name -> Q [Dec]
    -- the functions that make the instructions of a type (a tuple of them, in
    --  order, for a union), as programs of a FreeMonad, or whatever lift makes
    --  of them (Control.Monad.Trans.Free's liftF, say). One that doesn't have
    --  any arguments is the program itself. If the type isn't a Functor yet,
    --  this also derives it.
    """  #37 (line in Coconut source)
    _coconut_where_makers_0 = tuple((makeFreeCon(con, lift) for con in constructors_of(tp)))  #39 (line in Coconut source)


    return _coconut_where_makers_0[0] if (hasattr)(tp, "_fields") else _coconut_where_makers_0  #38 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeFree)  #29 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def makeFreeCon(con: T.Any, lift: _coconut.typing.Callable[[T.Any], T.Any]=liftF) -> T.Any:  #42 (line in Coconut source)
    """
    makeFreeCon :: Name -> Q [Dec]
    -- makeFree, for one constructor
    """  #46 (line in Coconut source)
    if not (defines)(con, "__fmap__"):  #47 (line in Coconut source)
        deriving(Functor)(con)  #48 (line in Coconut source)
    shapes = shapes_of(con)  #49 (line in Coconut source)
    rest = [  #50 (line in Coconut source)
        _continuation(con, shape) for shape in shapes if not (isinstance)(shape, Constant)]  #51 (line in Coconut source)
    if len(rest) > 1:  #53 (line in Coconut source)
        raise TypeError(  #54 (line in Coconut source)
            f"makeFree: {con.__name__} has more than one field for the rest of the program")  #55 (line in Coconut source)
    named = [  #57 (line in Coconut source)
        name for name, shape in zip(con._fields, shapes) if (isinstance)(shape, Constant)]  #58 (line in Coconut source)

    @_coconut_tco  #61 (line in Coconut source)
    def instruction(*args: T.Any, **kwargs: T.Any) -> T.Any:  #61 (line in Coconut source)
        given = {**dict(zip(named, args)), **kwargs}  #62 (line in Coconut source)
        if len(args) > len(named) or set(given) != set(named):  #63 (line in Coconut source)
            raise TypeError(  #64 (line in Coconut source)
                f"{con.__name__} takes {', '.join(named) or 'no arguments'}, but it was given {given}")  #65 (line in Coconut source)
        return _coconut_tail_call_of(lift)(  #67 (line in Coconut source)
            con(*(  #68 (line in Coconut source)
                    given[name] if (isinstance)(shape, Constant) else rest[0]  #70 (line in Coconut source)
                    for name, shape in zip(con._fields, shapes))))  #71 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(instruction, None, lambda: {"T": lambda: T})  #61 (line in Coconut source)


    if named:  #76 (line in Coconut source)
        return instruction  #76 (line in Coconut source)
    return _coconut_tail_call_of(instruction)()  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(makeFreeCon)  #42 (line in Coconut source)


if TYPE_CHECKING:  #79 (line in Coconut source)
    def _continuation(con: T.Any, shape: Shape) -> T.Any:  #79 (line in Coconut source)
        """What a field for the rest of the program is, when the rest is only the instruction's result."""  #79 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Element, 'Element', 0)  # type: _coconut_matched_fields  #82 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Element, 'Element', 0)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Element, 'Element', 0)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Result, 'Result', 2)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Element, 'Element', 0)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Element, _coconut.typing.cast(Element, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #82 (line in Coconut source)
        if _coconut.is_instance(shape, _coconut_case_instance_0):  #82 (line in Coconut source)
            return ()  #82 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Element, _coconut.typing.cast(Element, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #83 (line in Coconut source)
        if _coconut.isinstance(shape, Result) and _coconut.bool():  #83 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Result)(shape))[0]  #83 (line in Coconut source)
            assert _coconut_case_item_0 == 0  #83 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Result)(shape))[1]  #83 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_1)  #83 (line in Coconut source)
            return lambda: ()  #83 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Element, _coconut.typing.cast(Element, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #84 (line in Coconut source)
        if _coconut.isinstance(shape, Result) and _coconut.bool():  #84 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Result)(shape))[0]  #84 (line in Coconut source)
            assert (_coconut_case_item_2 == 1 or _coconut_case_item_2 is None)  #84 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Result)(shape))[1]  #84 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_2)  #84 (line in Coconut source)
            return ident  #84 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Element, _coconut.typing.cast(Element, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #85 (line in Coconut source)
        if _coconut.isinstance(shape, Result) and _coconut.bool():  #85 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Result)(shape))[1]  #85 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_3)  #85 (line in Coconut source)
            return lambda *args: args  #85 (line in Coconut source)
        raise TypeError(  #87 (line in Coconut source)
            f"makeFree: {con.__name__} has the rest of the program inside of something else")  #88 (line in Coconut source)


else:  #79 (line in Coconut source)
    @_coconut_match_params('2 con, shape', {"con": 'T.Any', "shape": 'Shape', "return": 'T.Any'})  #79 (line in Coconut source)
    def _continuation(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
        """What a field for the rest of the program is, when the rest is only the instruction's result."""  #79 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        if not TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_temp_1 = _coconut_sentinel  #79 (line in Coconut source)
        if not _coconut_match_check_0:  #82 (line in Coconut source)
            if _coconut_match_args_len == 2:  #82 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #82 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Element if TYPE_CHECKING or _coconut_type(Element) is _coconut_type else _coconut_checkable(Element)):  #82 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Element, 'Element', 0)  # type: _coconut_matched_fields  #82 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #82 (line in Coconut source)
                        if not _coconut_match_kwargs:  #82 (line in Coconut source)
                            _coconut_match_check_0 = True  #82 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #82 (line in Coconut source)
                        _coconut_match_check_0 = None  #82 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Element, 'Element', 0, ())  #82 (line in Coconut source)
            if _coconut_match_check_0:  #82 (line in Coconut source)

                return ()  #82 (line in Coconut source)

        if not _coconut_match_check_0:  #83 (line in Coconut source)
            if not TYPE_CHECKING:  #83 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Result if TYPE_CHECKING or _coconut_type(Result) is _coconut_type else _coconut_checkable(Result))) if _coconut_match_args_len == 2 else False  #83 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #83 (line in Coconut source)
                if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #83 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Result if TYPE_CHECKING or _coconut_type(Result) is _coconut_type else _coconut_checkable(Result))):  #83 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_4, Result, 'Result', 2)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_0[0] == 0):  #83 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_0[1]  #83 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_5, Element if TYPE_CHECKING or _coconut_type(Element) is _coconut_type else _coconut_checkable(Element)):  #83 (line in Coconut source)
                                _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_5, Element, 'Element', 0)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                                if _coconut_match_temp_1 is not None:  #83 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                                        _coconut_match_check_0 = True  #83 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #83 (line in Coconut source)
                                    _coconut_match_check_0 = None  #83 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_5, Element, 'Element', 0, ())  #83 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #83 (line in Coconut source)
                            _coconut_match_check_0 = None  #83 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Result, 'Result', 2, ())  #83 (line in Coconut source)
                if _coconut_match_check_0:  #83 (line in Coconut source)

                    return lambda: ()  #83 (line in Coconut source)

        if not _coconut_match_check_0:  #84 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #84 (line in Coconut source)
                if _coconut_match_args_len == 2:  #84 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #84 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_6, Result if TYPE_CHECKING or _coconut_type(Result) is _coconut_type else _coconut_checkable(Result))):  #84 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Result, 'Result', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_6 else _coconut_match_temp_6  # type: _coconut_matched_fields  #84 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #84 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[0]  #84 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_temp_7[1]  #84 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_9 or _coconut.isinstance(_coconut_match_temp_9, Element if TYPE_CHECKING or _coconut_type(Element) is _coconut_type else _coconut_checkable(Element))):  #84 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Element, 'Element', 0) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_9 else _coconut_match_temp_9  # type: _coconut_matched_fields  #84 (line in Coconut source)
                                if _coconut_match_temp_10 is not None:  #84 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                        _coconut_match_check_0 = True  #84 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #84 (line in Coconut source)
                                    _coconut_match_check_0 = None  #84 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_9, Element, 'Element', 0, ())  #84 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #84 (line in Coconut source)
                            _coconut_match_check_0 = None  #84 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, Result, 'Result', 2, ())  #84 (line in Coconut source)
                if _coconut_match_check_0:  #84 (line in Coconut source)
                    _coconut_match_check_0 = False  #84 (line in Coconut source)
                    if not _coconut_match_check_0:  #84 (line in Coconut source)
                        if _coconut_match_temp_8 == 1:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)

                    if not _coconut_match_check_0:  #84 (line in Coconut source)
                        if _coconut_match_temp_8 is None:  #84 (line in Coconut source)
                            _coconut_match_check_0 = True  #84 (line in Coconut source)

                if _coconut_match_check_0:  #84 (line in Coconut source)

                    return ident  #84 (line in Coconut source)

        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #85 (line in Coconut source)
                if _coconut_match_args_len == 2:  #85 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1]  #85 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_11, Result if TYPE_CHECKING or _coconut_type(Result) is _coconut_type else _coconut_checkable(Result))):  #85 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, Result, 'Result', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_11 else _coconut_match_temp_11  # type: _coconut_matched_fields  #85 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #85 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_temp_12[1]  #85 (line in Coconut source)
                            if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_13 or _coconut.isinstance(_coconut_match_temp_13, Element if TYPE_CHECKING or _coconut_type(Element) is _coconut_type else _coconut_checkable(Element))):  #85 (line in Coconut source)
                                _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Element, 'Element', 0) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_13 else _coconut_match_temp_13  # type: _coconut_matched_fields  #85 (line in Coconut source)
                                if _coconut_match_temp_14 is not None:  #85 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                        _coconut_match_check_0 = True  #85 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #85 (line in Coconut source)
                                    _coconut_match_check_0 = None  #85 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_13, Element, 'Element', 0, ())  #85 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #85 (line in Coconut source)
                            _coconut_match_check_0 = None  #85 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_11, Result, 'Result', 2, ())  #85 (line in Coconut source)
                if _coconut_match_check_0:  #85 (line in Coconut source)

                    return lambda *args: args  #85 (line in Coconut source)

        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("con" not in _coconut_match_kwargs):  #86 (line in Coconut source)
                _coconut_match_set_name_con = _coconut_match_args[0]  #86 (line in Coconut source)
                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                    _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)
                con = _coconut_match_set_name_con  #86 (line in Coconut source)

                raise TypeError(  #87 (line in Coconut source)
                    f"makeFree: {con.__name__} has the rest of the program inside of something else")  #88 (line in Coconut source)



        if not _coconut_match_check_0:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _continuation', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #79 (line in Coconut source)




__all__ = ["makeFree", "makeFreeCon"]  #92 (line in Coconut source)
