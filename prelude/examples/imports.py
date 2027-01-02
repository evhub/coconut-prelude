#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9f1624b7

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/imports.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Draws what the modules of a Python package import from each other:

    python -m prelude.examples.imports src/mypackage imports.svg
    python -m prelude.examples.imports src/mypackage imports.gv     # Dot code, without Graphviz

Each folder is a cluster, and modules are darker the more others import them.
An import isn't drawn if other ones already lead to the same module.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import ast  #11 (line in Coconut source)
if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
from pathlib import Path  #13 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #15 (line in Coconut source)
from prelude.Control.Monad import void  #16 (line in Coconut source)
from prelude.base.do_notation import do  #17 (line in Coconut source)
from prelude.Data.Colour import blend  #18 (line in Coconut source)
from prelude.Data.Colour.Names import steelblue  #19 (line in Coconut source)
from prelude.Data.Colour.Names import white  #19 (line in Coconut source)
from prelude.Data.GraphViz import BoxShape  #20 (line in Coconut source)
from prelude.Data.GraphViz import C  #20 (line in Coconut source)
from prelude.Data.GraphViz import DotGraph  #20 (line in Coconut source)
from prelude.Data.GraphViz import GraphAttrs  #20 (line in Coconut source)
from prelude.Data.GraphViz import N  #20 (line in Coconut source)
from prelude.Data.GraphViz import NodeAttrs  #20 (line in Coconut source)
from prelude.Data.GraphViz import NodeCluster  #20 (line in Coconut source)
from prelude.Data.GraphViz import Params  #20 (line in Coconut source)
from prelude.Data.GraphViz import Png  #20 (line in Coconut source)
from prelude.Data.GraphViz import Str  #20 (line in Coconut source)
from prelude.Data.GraphViz import Svg  #20 (line in Coconut source)
from prelude.Data.GraphViz import filled  #20 (line in Coconut source)
from prelude.Data.GraphViz import graphElemsToDot  #20 (line in Coconut source)
from prelude.Data.GraphViz import quitWithoutGraphviz  #20 (line in Coconut source)
from prelude.Data.GraphViz import rounded  #20 (line in Coconut source)
from prelude.Data.GraphViz import runGraphviz  #20 (line in Coconut source)
from prelude.Data.GraphViz import shape  #20 (line in Coconut source)
from prelude.Data.GraphViz import style  #20 (line in Coconut source)
from prelude.Data.GraphViz import styles  #20 (line in Coconut source)
from prelude.Data.GraphViz import textLabel  #20 (line in Coconut source)
from prelude.Data.GraphViz.Algorithms import transitiveReduction  #42 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors import fromColour  #43 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Colors import toWColor  #43 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import FillColor  #44 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import FromLeft  #44 (line in Coconut source)
from prelude.Data.GraphViz.Attributes.Complete import RankDir  #44 (line in Coconut source)
from prelude.Data.GraphViz.Commands.IO import writeDotFile  #45 (line in Coconut source)
from prelude.System.Environment import getArgs  #46 (line in Coconut source)
from prelude.System.Exit import die  #47 (line in Coconut source)


def modules(root: Path) -> T.Mapping[str, Path]:  #50 (line in Coconut source)
    """The modules in a package's folder, by their full names."""  #51 (line in Coconut source)
    # (the first folder that isn't a package itself)
    _coconut_where_folder_0 = next((up for up in root.parents if not (up / "__init__.py").exists()))  #57 (line in Coconut source)


    return {  #52 (line in Coconut source)
        ".".join(_name_in(path.relative_to(_coconut_where_folder_0))): path  #53 (line in Coconut source)
        for path in sorted(root.rglob("*.py"))}  #54 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(modules)  #50 (line in Coconut source)


def _name_in(path: Path) -> _coconut.typing.Sequence[str]:  #60 (line in Coconut source)
    return path.parent.parts if path.stem == "__init__" else path.with_suffix("").parts  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_in)  #60 (line in Coconut source)


if TYPE_CHECKING:  #64 (line in Coconut source)
    def imported(package: _coconut.typing.Sequence[str], node: ast.AST) -> _coconut.typing.Sequence[_coconut.typing.Sequence[str]]:  #64 (line in Coconut source)
        """
    The names that a statement in a module may import, the longest first. The
    module's package is what relative imports start from.
    """  #64 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, ast.Import, 'ast.Import', 0, ('names',))  # type: _coconut_matched_fields  #70 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ast.ImportFrom, 'ast.ImportFrom', 0, ('module', 'names', 'level'))  # type: _coconut_matched_fields  #71 (line in Coconut source)
        if _coconut.isinstance(node, ast.Import):  #70 (line in Coconut source)
            _coconut_case_names_0 = _coconut_sentinel  #70 (line in Coconut source)
            return [[alias.name,] for alias in _coconut_case_names_0]  #70 (line in Coconut source)
        if _coconut.isinstance(node, ast.ImportFrom):  #71 (line in Coconut source)
            module = _coconut_case_names_1 = level = _coconut_sentinel  #71 (line in Coconut source)
            _coconut_where_start_0 = package[:len(package) - level + 1] if level else []  #73 (line in Coconut source)
            _coconut_where_base_0 = ".".join([*_coconut_where_start_0, *([module,] if module else [])])  #74 (line in Coconut source)
            return [[f"{_coconut_where_base_0}.{alias.name}", _coconut_where_base_0] for alias in _coconut_case_names_1]  #72 (line in Coconut source)

        return []  #75 (line in Coconut source)


else:  #64 (line in Coconut source)
    @_coconut_match_params('2 package, node', {"package": '_coconut.typing.Sequence[str]', "node": 'ast.AST', "return": '_coconut.typing.Sequence[_coconut.typing.Sequence[str]]'})  #64 (line in Coconut source)
    def imported(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #64 (line in Coconut source)
        """
    The names that a statement in a module may import, the longest first. The
    module's package is what relative imports start from.
    """  #64 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #64 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #64 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #64 (line in Coconut source)
        if not _coconut_match_check_0:  #70 (line in Coconut source)
            if _coconut_match_args_len == 2:  #70 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #70 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_0, ast.Import):  #70 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ast.Import, 'ast.Import', 0, ('names',))  # type: _coconut_matched_fields  #70 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #70 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut.getattr(_coconut_match_temp_0, 'names', _coconut_sentinel)  #70 (line in Coconut source)
                        if _coconut_match_temp_2 is not _coconut_sentinel:  #70 (line in Coconut source)
                            _coconut_match_set_name_names = _coconut_match_temp_2  #70 (line in Coconut source)
                            if not _coconut_match_kwargs:  #70 (line in Coconut source)
                                _coconut_match_check_0 = True  #70 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #70 (line in Coconut source)
                        _coconut_match_check_0 = None  #70 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, ast.Import, 'ast.Import', 0, ('names',))  #70 (line in Coconut source)
            if _coconut_match_check_0:  #70 (line in Coconut source)
                names = _coconut_match_set_name_names  #70 (line in Coconut source)

                return [[alias.name,] for alias in names]  #70 (line in Coconut source)

        if not _coconut_match_check_0:  #71 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("package" not in _coconut_match_kwargs):  #71 (line in Coconut source)
                _coconut_match_set_name_package = _coconut_match_args[0]  #71 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #71 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_3, ast.ImportFrom):  #71 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, ast.ImportFrom, 'ast.ImportFrom', 0, ('module', 'names', 'level'))  # type: _coconut_matched_fields  #71 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #71 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut.getattr(_coconut_match_temp_3, 'module', _coconut_sentinel)  #71 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut.getattr(_coconut_match_temp_3, 'names', _coconut_sentinel)  #71 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut.getattr(_coconut_match_temp_3, 'level', _coconut_sentinel)  #71 (line in Coconut source)
                        if (_coconut_match_temp_5 is not _coconut_sentinel) and (_coconut_match_temp_6 is not _coconut_sentinel) and (_coconut_match_temp_7 is not _coconut_sentinel):  #71 (line in Coconut source)
                            _coconut_match_set_name_module = _coconut_match_temp_5  #71 (line in Coconut source)
                            _coconut_match_set_name_names = _coconut_match_temp_6  #71 (line in Coconut source)
                            _coconut_match_set_name_level = _coconut_match_temp_7  #71 (line in Coconut source)
                            if not _coconut_match_kwargs:  #71 (line in Coconut source)
                                _coconut_match_check_0 = True  #71 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #71 (line in Coconut source)
                        _coconut_match_check_0 = None  #71 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, ast.ImportFrom, 'ast.ImportFrom', 0, ('module', 'names', 'level'))  #71 (line in Coconut source)
            if _coconut_match_check_0:  #71 (line in Coconut source)
                package = _coconut_match_set_name_package  #71 (line in Coconut source)
                module = _coconut_match_set_name_module  #71 (line in Coconut source)
                names = _coconut_match_set_name_names  #71 (line in Coconut source)
                level = _coconut_match_set_name_level  #71 (line in Coconut source)

                _coconut_where_start_0 = package[:len(package) - level + 1] if level else []  #73 (line in Coconut source)
                _coconut_where_base_0 = ".".join([*_coconut_where_start_0, *([module,] if module else [])])  #74 (line in Coconut source)
                return [[f"{_coconut_where_base_0}.{alias.name}", _coconut_where_base_0] for alias in names]  #72 (line in Coconut source)


        if not _coconut_match_check_0:  #75 (line in Coconut source)
            if _coconut_match_args_len == 2:  #75 (line in Coconut source)
                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                    _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)

                return []  #75 (line in Coconut source)



        if not _coconut_match_check_0:  #64 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def imported', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #64 (line in Coconut source)




def imports(found: T.Mapping[str, Path], name: str) -> T.Set[str]:  #78 (line in Coconut source)
    """The other modules that a module imports."""  #79 (line in Coconut source)
    _coconut_where_parts_0 = name.split(".")  #87 (line in Coconut source)
    _coconut_where_package_0 = _coconut_where_parts_0 if found[name].stem == "__init__" else _coconut_where_parts_0[:-1]  #88 (line in Coconut source)


    return {  #80 (line in Coconut source)
        target  #81 (line in Coconut source)
        for node in ast.walk(ast.parse(found[name].read_text("utf-8")))  #82 (line in Coconut source)
        for names in imported(_coconut_where_package_0, node)  #83 (line in Coconut source)
        for target in [n for n in names if n in found][:1]  #84 (line in Coconut source)
        if target != name}  #85 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(imports)  #78 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def cluster(root: str, node: (_coconut.typing.Tuple[str, bool])) -> NodeCluster[str, (_coconut.typing.Tuple[str, bool])]:  #91 (line in Coconut source)
    """A module in the clusters of the packages that it's in, below the root."""  #92 (line in Coconut source)
    _coconut_where_name_0, _coconut_where_is_package_0 = node  #94 (line in Coconut source)
    _coconut_where_parts_1 = _coconut_where_name_0.split(".")  #95 (line in Coconut source)
    _coconut_where_below_0 = range(root.count(".") + 2, len(_coconut_where_parts_1) + _coconut_where_is_package_0)  #96 (line in Coconut source)
    _coconut_where_packages_0 = [".".join(_coconut_where_parts_1[:i]) for i in _coconut_where_below_0]  #97 (line in Coconut source)


    return _coconut_tail_call_of(foldr)(C, N(node), _coconut_where_packages_0)  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(cluster)  #91 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def drawing(root: Path) -> DotGraph[str]:  #100 (line in Coconut source)
    """The graph of a package's modules."""  #101 (line in Coconut source)
    _coconut_where_found_0 = modules(root)  #121 (line in Coconut source)
    _coconut_where_edges_0 = [  #122 (line in Coconut source)
        (name, target) for name in _coconut_where_found_0 for target in sorted(imports(_coconut_where_found_0, name))]  #123 (line in Coconut source)
    _coconut_where_importers_0 = {  #125 (line in Coconut source)
        name: sum((1 for _, target in _coconut_where_edges_0 if target == name)) for name in _coconut_where_found_0}  #126 (line in Coconut source)
    _coconut_where_most_0 = max([1, *_coconut_where_importers_0.values()])  #128 (line in Coconut source)
    _coconut_where_shade_0 = lambda name: _coconut_where_importers_0[name] / _coconut_where_most_0  #129 (line in Coconut source)
    _coconut_where_package_1 = min(_coconut_where_found_0, key=len)  #130 (line in Coconut source)


    return _coconut_tail_call_of((transitiveReduction))(graphElemsToDot(  #102 (line in Coconut source)
        Params(  #103 (line in Coconut source)
            globalAttributes=[  #104 (line in Coconut source)
                GraphAttrs([RankDir(FromLeft()),]),  #105 (line in Coconut source)
                NodeAttrs([shape(BoxShape()), styles([filled, rounded])])],  #106 (line in Coconut source)
            clusterBy=_coconut_partial(cluster, _coconut_where_package_1),  #108 (line in Coconut source)
            clusterID=Str,  #109 (line in Coconut source)
            fmtCluster=lambda name: [GraphAttrs([textLabel(_last(name)), style(rounded)]),],  #110 (line in Coconut source)
            fmtNode=lambda node: [  #111 (line in Coconut source)
                textLabel(_last(node[0])),  #112 (line in Coconut source)
                FillColor(  #113 (line in Coconut source)
                    [toWColor(fromColour(blend(_coconut_where_shade_0(node[0]), steelblue, white))),])]),  #114 (line in Coconut source)
        [(name, path.stem == "__init__") for name, path in _coconut_where_found_0.items()],  #118 (line in Coconut source)
        [(a, b, ()) for a, b in _coconut_where_edges_0]))  #119 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawing)  #100 (line in Coconut source)


def _last(name: str) -> str:  #133 (line in Coconut source)
    return name.split(".")[-1]  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_last)  #133 (line in Coconut source)


@do  #136 (line in Coconut source)
@_coconut_lazy_annotated  #137 (line in Coconut source)
async def main() -> IO[Unit]:  #137 (line in Coconut source)
    _coconut_case_match_to_0 = await getArgs  #138 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #139 (line in Coconut source)
    if TYPE_CHECKING:  #139 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #139 (line in Coconut source)
        _coconut_match_set_name_folder = _coconut.unmatched  #139 (line in Coconut source)
        _coconut_match_set_name_output = _coconut.unmatched  #139 (line in Coconut source)
        folder = _coconut.unmatched  #139 (line in Coconut source)
        output = _coconut.unmatched  #139 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #139 (line in Coconut source)
        _coconut_match_set_name_folder = _coconut_case_match_to_0[0]  #139 (line in Coconut source)
        _coconut_match_set_name_output = _coconut_case_match_to_0[1]  #139 (line in Coconut source)
        _coconut_case_match_check_0 = True  #139 (line in Coconut source)
    if _coconut_case_match_check_0:  #139 (line in Coconut source)
        folder = _coconut_match_set_name_folder  #139 (line in Coconut source)
        output = _coconut_match_set_name_output  #139 (line in Coconut source)
    if _coconut_case_match_check_0 and not (Path(folder).is_dir()):  #139 (line in Coconut source)
        _coconut_case_match_check_0 = False  #139 (line in Coconut source)

    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #139 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [folder, output]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #139 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #139 (line in Coconut source)
        if TYPE_CHECKING:  #139 (line in Coconut source)
            assert Path(folder).is_dir()  #139 (line in Coconut source)
        graph = drawing(Path(folder).resolve())  #140 (line in Coconut source)
        if output.endswith(".gv"):  #141 (line in Coconut source)
            return writeDotFile(output, graph)  #142 (line in Coconut source)
        await quitWithoutGraphviz(  #143 (line in Coconut source)
            "Graphviz isn't installed, so only a .gv file can be made")  #144 (line in Coconut source)
        return void(  #146 (line in Coconut source)
            runGraphviz(graph, Png() if output.endswith(".png") else Svg(), output))  #147 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #149 (line in Coconut source)
        return die(  #150 (line in Coconut source)
            "Usage: python -m prelude.examples.imports FOLDER (FILE.svg | FILE.png | FILE.gv)")  #151 (line in Coconut source)



if __name__ == "__main__":  #155 (line in Coconut source)
    unIO(main())  #156 (line in Coconut source)
