#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x675fbff8

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/examples/drawing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pictures, as SVG files: a tree, whose branches are arrows, and a snowflake.

    python -m prelude.examples.drawing -o tree.svg -w 400 -S tree
    python -m prelude.examples.drawing -o snowflake.svg -w 400 -S snowflake
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA  #8 (line in Coconut source)
from prelude import *  # NOQA  #8 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA  #8 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #9 (line in Coconut source)
from prelude.Data.Tree import Tree  #10 (line in Coconut source)
from prelude.Data.Tree import foldTree  #10 (line in Coconut source)
from prelude.Data.Tree import unfoldTree  #10 (line in Coconut source)
from prelude.Diagrams.Backend.SVG.CmdLine import mainWith  #11 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Diagrams.Prelude")  # NOQA  #12 (line in Coconut source)
from prelude.Diagrams.Prelude import *  # NOQA  #12 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA  #12 (line in Coconut source)
from prelude.Diagrams.Prelude import _coconut_op_U2e_U3e  #13 (line in Coconut source)
from prelude.Diagrams.Prelude import _coconut_op_U2e_U3e_U3e  #13 (line in Coconut source)


@_coconut_tco  #16 (line in Coconut source)
def label(name: str) -> QDiagram:  #16 (line in Coconut source)
    """A name in a rounded box, which arrows can point to."""  #17 (line in Coconut source)
    return _coconut_tail_call_of((named))("root", ((_coconut_op_U3c_U3e)(  #18 (line in Coconut source)
        ((fontSizeL)(0.5, text(name))),  #19 (line in Coconut source)
        ((lw)(thin, (fc)(lavender, roundedRect(0.5 + 0.28 * len(name), 0.9, 0.2)))))))  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(label)  #16 (line in Coconut source)


@_coconut_tco  #24 (line in Coconut source)
def drawn_tree(tree: Tree[str]) -> QDiagram:  #24 (line in Coconut source)
    """Each node over its children, with an arrow to each of them."""  #25 (line in Coconut source)
    return _coconut_tail_call_of((foldTree))(lambda name, children: with_children(label(name), children), tree)  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drawn_tree)  #24 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def with_children(parent: QDiagram, children: _coconut.typing.Sequence[QDiagram]) -> QDiagram:  #29 (line in Coconut source)
    if not children:  #30 (line in Coconut source)
        return parent  #31 (line in Coconut source)
    # (what's named in each child goes under its number, so that names stay different)
    row = (  #33 (line in Coconut source)
        (centerX)(  #36 (line in Coconut source)
        (hsep)(0.4, [(_coconut_op_U2e_U3e_U3e)(  #35 (line in Coconut source)
        i, alignT(child)) for i, child in enumerate(children)])))  #34 (line in Coconut source)
    arrows = [_coconut_partial(connectOutside, "root", (_coconut_op_U2e_U3e)(i, "root")) for i in range(len(children))]  #38 (line in Coconut source)
    return _coconut_tail_call_of(applyAll)(arrows, vsep(0.7, [parent, row]))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_children)  #29 (line in Coconut source)


def halves(numbers: _coconut.typing.Sequence[int]) -> (_coconut.typing.Tuple[str, _coconut.typing.Sequence[_coconut.typing.Sequence[int]]]):  #42 (line in Coconut source)
    """What a merge sort does with some numbers: a node for them, and one for each half."""  #43 (line in Coconut source)
    middle = len(numbers) // 2  #44 (line in Coconut source)
    return (  #45 (line in Coconut source)
        " ".join(map(str, numbers)),  #46 (line in Coconut source)
        [numbers[:middle], numbers[middle:]] if middle else [])  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(halves)  #42 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def merge_sort(numbers: _coconut.typing.Sequence[int]) -> QDiagram:  #51 (line in Coconut source)
    """How a merge sort divides some numbers."""  #52 (line in Coconut source)
    return _coconut_tail_call_of((frame))(0.2,  #53 (line in Coconut source)
        (drawn_tree)(  #55 (line in Coconut source)
        unfoldTree(halves, numbers)))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge_sort)  #51 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def bumped(line: Trail) -> Trail:  #60 (line in Coconut source)
    """A line, in place of whose middle there's a smaller triangle's other two sides."""  #61 (line in Coconut source)
    third = (scale)(1 / 3, line)  #62 (line in Coconut source)
    return _coconut_tail_call_of(mconcat)([third, (rotateBy)(1 / 6, third), (rotateBy)(-1 / 6, third), third])  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bumped)  #60 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def snowflake(depth: int) -> QDiagram:  #66 (line in Coconut source)
    """Koch's snowflake: a triangle whose sides are bumped again and again."""  #67 (line in Coconut source)
    side = iterateN(depth + 1, bumped, toTrail(fromOffsets([unitX,])))[-1]  #68 (line in Coconut source)
    return _coconut_tail_call_of((frame))(0.05, (centerXY)((lw)(none, (fc)(steelblue,  #69 (line in Coconut source)
        (strokeTrail)((glueTrail)((mconcat)(  #71 (line in Coconut source)
        [(rotateBy)(-i / 3, side) for i in range(3)])))))))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snowflake)  #66 (line in Coconut source)


main = mainWith({"tree": merge_sort([5, 2, 8, 1, 9, 3]), "snowflake": snowflake(4)})  #76 (line in Coconut source)

if __name__ == "__main__":  #78 (line in Coconut source)
    unIO(main)  #79 (line in Coconut source)
