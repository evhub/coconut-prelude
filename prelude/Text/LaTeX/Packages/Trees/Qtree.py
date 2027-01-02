#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2da5e0f7

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Text/LaTeX/Packages/Trees/Qtree.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.LaTeX.Packages.Trees.Qtree (the HaTeX package): draws trees.

    tree(textbf, Node(Just("root"), [Leaf("one"), Leaf("two")]))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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

from prelude.Data.Maybe import maybe  #9 (line in Coconut source)
from prelude.Text.LaTeX.Base.Class import Inline  #10 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import LaTeX  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXBraces  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXCommS  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXEmpty  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import TeXRaw  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import joined  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import protectString  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Internal import toLaTeXC  #11 (line in Coconut source)
from prelude.Text.LaTeX.Base.Render import render  #21 (line in Coconut source)
from prelude.Text.LaTeX.Packages.Trees import Leaf  #22 (line in Coconut source)
from prelude.Text.LaTeX.Packages.Trees import Node  #22 (line in Coconut source)
from prelude.Text.LaTeX.Packages.Trees import Tree  #22 (line in Coconut source)


#: qtree :: PackageName
qtree = "qtree"  #26 (line in Coconut source)


if TYPE_CHECKING:  #29 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    def _drawn(func: _coconut.typing.Callable[[_coconut_typevar_A_0], Inline], t: Tree[_coconut_typevar_A_0]) -> LaTeX:  #29 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #29 (line in Coconut source)
            if _coconut.isinstance(t, _coconut.unhandled_data_type(Leaf, 1)[0] or Leaf) or _coconut.isinstance(t, _coconut.unhandled_data_type(Node, 2)[0] or Node):  #29 (line in Coconut source)
                pass  #29 (line in Coconut source)
            else:  #29 (line in Coconut source)
                _coconut.match_must_be_total(t)  #29 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Leaf, 'Leaf', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Node, 'Node', 2)  # type: _coconut_matched_fields  #32 (line in Coconut source)
        if _coconut.isinstance(t, Leaf):  #31 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Leaf)(t))[0]  #31 (line in Coconut source)
            return TeXBraces(toLaTeXC(func(_coconut_case_x_0)))  #31 (line in Coconut source)
        if _coconut.isinstance(t, Node):  #32 (line in Coconut source)
            value = _coconut.data_fields_tuple(_coconut.fields_of(Node)(t))[0]  #32 (line in Coconut source)
            children = _coconut.data_fields_tuple(_coconut.fields_of(Node)(t))[1]  #32 (line in Coconut source)
            return joined([  #32 (line in Coconut source)
                TeXRaw("["),  #33 (line in Coconut source)
                maybe(  #34 (line in Coconut source)
                    TeXEmpty(),  #35 (line in Coconut source)
                    lambda x: joined([TeXRaw("."), TeXBraces(toLaTeXC(func(x)))]),  #36 (line in Coconut source)
                    value),  #37 (line in Coconut source)
                *(l for child in children for l in (TeXRaw(" "), _drawn(func, child))),  #39 (line in Coconut source)
                *([] if children else [TeXRaw(" "),]),  #40 (line in Coconut source)
                TeXRaw(" ]")])  #41 (line in Coconut source)


        raise _coconut.NotImplementedError  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    @_coconut_tco  #29 (line in Coconut source)
    @_coconut_match_params('2 func, t', {"return": 'LaTeX'})  #29 (line in Coconut source)
    def _drawn(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #29 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #29 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #29 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #29 (line in Coconut source)
        if not _coconut_match_check_0:  #31 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #31 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #31 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #31 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Leaf if TYPE_CHECKING or _coconut_type(Leaf) is _coconut_type else _coconut_checkable(Leaf)):  #31 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Leaf, 'Leaf', 1)  # type: _coconut_matched_fields  #31 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #31 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #31 (line in Coconut source)
                        if not _coconut_match_kwargs:  #31 (line in Coconut source)
                            _coconut_match_check_0 = True  #31 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #31 (line in Coconut source)
                        _coconut_match_check_0 = None  #31 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Leaf, 'Leaf', 1, ())  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                func = _coconut_match_set_name_func  #31 (line in Coconut source)
                x = _coconut_match_set_name_x  #31 (line in Coconut source)

                return _coconut_tail_call_of(TeXBraces)(toLaTeXC(func(x)))  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #32 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #32 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #32 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #32 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Node if TYPE_CHECKING or _coconut_type(Node) is _coconut_type else _coconut_checkable(Node)):  #32 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Node, 'Node', 2)  # type: _coconut_matched_fields  #32 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #32 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_3[0]  #32 (line in Coconut source)
                        _coconut_match_set_name_children = _coconut_match_temp_3[1]  #32 (line in Coconut source)
                        if not _coconut_match_kwargs:  #32 (line in Coconut source)
                            _coconut_match_check_0 = True  #32 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #32 (line in Coconut source)
                        _coconut_match_check_0 = None  #32 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Node, 'Node', 2, ())  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)
                func = _coconut_match_set_name_func  #32 (line in Coconut source)
                value = _coconut_match_set_name_value  #32 (line in Coconut source)
                children = _coconut_match_set_name_children  #32 (line in Coconut source)

                return _coconut_tail_call_of(joined)([  #32 (line in Coconut source)
                    TeXRaw("["),  #33 (line in Coconut source)
                    maybe(  #34 (line in Coconut source)
                        TeXEmpty(),  #35 (line in Coconut source)
                        lambda x: joined([TeXRaw("."), TeXBraces(toLaTeXC(func(x)))]),  #36 (line in Coconut source)
                        value),  #37 (line in Coconut source)
                    *(l for child in children for l in (TeXRaw(" "), _drawn(func, child))),  #39 (line in Coconut source)
                    *([] if children else [TeXRaw(" "),]),  #40 (line in Coconut source)
                    TeXRaw(" ]")])  #41 (line in Coconut source)



        if not _coconut_match_check_0:  #29 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _drawn[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #29 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #48 (line in Coconut source)
def tree(func: _coconut.typing.Callable[[_coconut_typevar_A_1], Inline], t: Tree[_coconut_typevar_A_1]) -> LaTeX:  #45 (line in Coconut source)
    """
    tree :: LaTeXC l => (a -> l) -> Tree a -> l
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(joined)([TeXCommS("Tree"), TeXRaw(" "), _drawn(func, t)])  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tree)  #45 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def rendertree(t: Tree[T.Any]) -> LaTeX:  #52 (line in Coconut source)
    """
    rendertree :: (Render a, LaTeXC l) => Tree a -> l
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(tree)(lambda x: TeXRaw(protectString(render(x))), t)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rendertree)  #52 (line in Coconut source)


__all__ = [  #59 (line in Coconut source)
    "qtree",  #60 (line in Coconut source)
    "rendertree",  #61 (line in Coconut source)
    "tree"]  #62 (line in Coconut source)
