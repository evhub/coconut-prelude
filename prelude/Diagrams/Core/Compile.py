#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x489b9178

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Diagrams/Core/Compile.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Diagrams.Core.Compile (the diagrams-core package): from a diagram to a tree
of what's to be drawn, for backends.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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

import math as _math  #8 (line in Coconut source)

from prelude.Data.Maybe import fromMaybe  #10 (line in Coconut source)
from prelude.Data.Tree import Node  #11 (line in Coconut source)
from prelude.Data.Tree.DUAL import _folded  #12 (line in Coconut source)
from prelude.Diagrams.Core.Envelope import size  #13 (line in Coconut source)
from prelude.Diagrams.Core.Style import unmeasureAttrs  #14 (line in Coconut source)
from prelude.Diagrams.Core.Transform import Transformation  #15 (line in Coconut source)
from prelude.Diagrams.Core.Transform import avgScale  #15 (line in Coconut source)
from prelude.Diagrams.Core.Transform import transform  #15 (line in Coconut source)
from prelude.Diagrams.Core.Types import Backend  #16 (line in Coconut source)
from prelude.Diagrams.Core.Types import DelayedLeaf  #16 (line in Coconut source)
from prelude.Diagrams.Core.Types import DownAnnots  #16 (line in Coconut source)
from prelude.Diagrams.Core.Types import QDiagram  #16 (line in Coconut source)
from prelude.Diagrams.Core.Types import RAnnot  #16 (line in Coconut source)
from prelude.Diagrams.Core.Types import REmpty  #16 (line in Coconut source)
from prelude.Diagrams.Core.Types import RPrim  #16 (line in Coconut source)
from prelude.Diagrams.Core.Types import RStyle  #16 (line in Coconut source)
from prelude.Diagrams.Core.Types import RTree  #16 (line in Coconut source)
from prelude.Diagrams.Core.Types import _down  #16 (line in Coconut source)


_nothing_there: RTree = Node(REmpty(), [])  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def _drawn(globalUnit: float, normalUnit: float, d: QDiagram) -> RTree:  #33 (line in Coconut source)
    """The primitives of a diagram, transformed, and with styles only in units of the output."""  #34 (line in Coconut source)

    if TYPE_CHECKING:  #36 (line in Coconut source)
        @_coconut_tco  #36 (line in Coconut source)
        def drawn_leaf(done: DownAnnots, x: T.Any) -> RTree:  #36 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, DelayedLeaf, 'DelayedLeaf', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
            if _coconut.isinstance(x, DelayedLeaf):  #38 (line in Coconut source)
                make = _coconut.data_fields_tuple(_coconut.fields_of(DelayedLeaf)(x))[0]  #38 (line in Coconut source)
                return Node(  #38 (line in Coconut source)
                    REmpty(),  #39 (line in Coconut source)
                    [_drawn(globalUnit, normalUnit, make(_down(done), globalUnit, normalUnit)),])  #40 (line in Coconut source)
            prim = x  #42 (line in Coconut source)
            return Node(RPrim(transform(_down(done).transformation, prim)), [])  #42 (line in Coconut source)

    else:  #36 (line in Coconut source)
        @_coconut_tco  #36 (line in Coconut source)
        @_coconut_match_params('2 done, x', {"done": 'DownAnnots', "x": 'T.Any', "return": 'RTree'}, closure={"DownAnnots": lambda: DownAnnots, "T": lambda: T, "RTree": lambda: RTree})  #36 (line in Coconut source)
        def drawn_leaf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
            if not _coconut_match_check_0:  #38 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #38 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #38 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #38 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, DelayedLeaf if TYPE_CHECKING or _coconut_type(DelayedLeaf) is _coconut_type else _coconut_checkable(DelayedLeaf)):  #38 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, DelayedLeaf, 'DelayedLeaf', 1)  # type: _coconut_matched_fields  #38 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #38 (line in Coconut source)
                            _coconut_match_set_name_make = _coconut_match_temp_1[0]  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #38 (line in Coconut source)
                            _coconut_match_check_0 = None  #38 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, DelayedLeaf, 'DelayedLeaf', 1, ())  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    done = _coconut_match_set_name_done  #38 (line in Coconut source)
                    make = _coconut_match_set_name_make  #38 (line in Coconut source)

                    return _coconut_tail_call_of(Node)(  #38 (line in Coconut source)
                        REmpty(),  #39 (line in Coconut source)
                        [_drawn(globalUnit, normalUnit, make(_down(done), globalUnit, normalUnit)),])  #40 (line in Coconut source)

            if not _coconut_match_check_0:  #42 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("done" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("prim" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("done")  #42 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("prim")  #42 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_temp_2  #42 (line in Coconut source)
                    _coconut_match_set_name_prim = _coconut_match_temp_3  #42 (line in Coconut source)
                    if not _coconut_match_kwargs:  #42 (line in Coconut source)
                        _coconut_match_check_0 = True  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    done = _coconut_match_set_name_done  #42 (line in Coconut source)
                    prim = _coconut_match_set_name_prim  #42 (line in Coconut source)

                    return _coconut_tail_call_of(Node)(RPrim(transform(_down(done).transformation, prim)), [])  #42 (line in Coconut source)


            if not _coconut_match_check_0:  #36 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def drawn_leaf', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #36 (line in Coconut source)




    @_coconut_tco  #44 (line in Coconut source)
    def styled(above: DownAnnots, own: DownAnnots, tree: RTree) -> RTree:  #44 (line in Coconut source)
        if not own.style.attributes:  #45 (line in Coconut source)
            return tree  #46 (line in Coconut source)
        style = own.style.__transform__(_down(above).transformation)  #47 (line in Coconut source)
        return _coconut_tail_call_of(Node)(RStyle(unmeasureAttrs(globalUnit, normalUnit, style)), [tree,])  #48 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(styled, None, lambda: {"DownAnnots": lambda: DownAnnots, "RTree": lambda: RTree})  #44 (line in Coconut source)


    return _coconut_tail_call_of(fromMaybe)(_nothing_there, _folded(  #50 (line in Coconut source)
        drawn_leaf,  #51 (line in Coconut source)
        _nothing_there,  #52 (line in Coconut source)
        lambda trees: Node(REmpty(), list(trees)),  #53 (line in Coconut source)
        styled,  #54 (line in Coconut source)
        lambda _, annotation, tree: Node(RAnnot(annotation), [tree,]),  #55 (line in Coconut source)
        d.tree))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_drawn)  #33 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def toRTree(globalToOutput: Transformation, d: QDiagram) -> RTree:  #60 (line in Coconut source)
    """
    toRTree :: Transformation v n -> QDiagram b v n m -> RTree b v n Annotation
    -- where d has already been transformed from its own units to the output's
    """  #64 (line in Coconut source)
    _coconut_where_dims_0 = size(d)  #66 (line in Coconut source)


    return _coconut_tail_call_of(_drawn)(avgScale(globalToOutput), _math.sqrt(_coconut_where_dims_0.x * _coconut_where_dims_0.y), d)  #65 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toRTree)  #60 (line in Coconut source)


def renderDiaT(backend: Backend, options: T.Any, d: QDiagram) -> (_coconut.typing.Tuple[Transformation, T.Any]):  #69 (line in Coconut source)
    """
    renderDiaT :: Backend b v n => b -> Options b v n -> QDiagram b v n m -> (Transformation v n, Result b v n)
    -- along with how it was transformed, to find what's at some place in the output
    """  #73 (line in Coconut source)
    adjusted, t, d2 = backend.__adjustDia__(options, d)  #74 (line in Coconut source)
    return (t, backend.__renderRTree__(adjusted, toRTree(t, d2)))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderDiaT)  #69 (line in Coconut source)


def renderDia(backend: Backend, options: T.Any, d: QDiagram) -> T.Any:  #78 (line in Coconut source)
    """
    renderDia :: Backend b v n => b -> Options b v n -> QDiagram b v n m -> Result b v n
    """  #81 (line in Coconut source)
    return renderDiaT(backend, options, d)[1]  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderDia)  #78 (line in Coconut source)


__all__ = ["toRTree", "renderDiaT", "renderDia"]  #85 (line in Coconut source)
