#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xabf86e39

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/examples/sudoku.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
A solver of sudokus (Ersatz), which says what's true of a solution, rather
than how to find it, and checks that there's only one.

    python -m prelude.examples.sudoku puzzle.txt

A puzzle is 81 digits, with a dot or a 0 for each empty cell. Spaces, new lines, and
the lines between boxes don't matter.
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



from itertools import combinations  #11 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (everything in the Prelude)  #13 (line in Coconut source)
from prelude import *  # NOQA (everything in the Prelude)  #13 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (everything in the Prelude)  #13 (line in Coconut source)
from prelude.Control.Monad.State import State  #14 (line in Coconut source)
from prelude.Ersatz import assert_  #15 (line in Coconut source)
from prelude.Ersatz import Bit  #15 (line in Coconut source)
from prelude.Ersatz import cdcl  #15 (line in Coconut source)
from prelude.Ersatz import exists  #15 (line in Coconut source)
from prelude.Ersatz import or_  #15 (line in Coconut source)
from prelude.Ersatz import SAT  #15 (line in Coconut source)
from prelude.Ersatz import solveWith  #15 (line in Coconut source)
from prelude.System.Environment import getArgs  #18 (line in Coconut source)
from prelude.System.Environment import getProgName  #18 (line in Coconut source)
from prelude.System.Exit import die  #19 (line in Coconut source)

if TYPE_CHECKING:  #21 (line in Coconut source)
    Grid = _coconut.TypeAliasType("Grid", '_coconut.typing.Sequence[_coconut.typing.Sequence[int]]')  # type: _coconut.typing.TypeAlias  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    Grid = _coconut_type_alias('Grid', '_coconut.typing.Sequence[_coconut.typing.Sequence[int]]', _coconut.globals())  #21 (line in Coconut source)



@_coconut_tco  #24 (line in Coconut source)
def parse(text: str) -> _coconut.typing.Optional[Grid]:  #24 (line in Coconut source)
    """The puzzle in a text, whose empty cells are 0s, or None if it isn't one."""  #25 (line in Coconut source)
    cells = [int(c) if c.isdecimal() else 0 for c in text if c.isdecimal() or c == "."]  #26 (line in Coconut source)
    if len(cells) == 81:  #27 (line in Coconut source)
        return _coconut_tail_call_of(list)(map(list, groupsof(9, cells)))  #27 (line in Coconut source)
    return None  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #24 (line in Coconut source)


def pretty(grid: Grid) -> str:  #30 (line in Coconut source)
    return "".join([line + "\n" for i, row in enumerate(grid) for line in (  #31 (line in Coconut source)
        *(["------+-------+------",] if i in (3, 6) else []),  #32 (line in Coconut source)
        " | ".join([" ".join(map(str, part)) for part in groupsof(3, row)]))])  #33 (line in Coconut source)


# The cells that have to be different from each other: rows, columns, and boxes.
if not TYPE_CHECKING: _coconut_lazy_annotate_def(pretty)  #30 (line in Coconut source)


_GROUPS = [  #38 (line in Coconut source)
    *([(i, j) for j in range(9)] for i in range(9)),  #39 (line in Coconut source)
    *([(i, j) for i in range(9)] for j in range(9)), *(  #40 (line in Coconut source)
        [(3 * i + k, 3 * j + m) for k in range(3) for m in range(3)]  #42 (line in Coconut source)
        for i in range(3)  #43 (line in Coconut source)
        for j in range(3))]  #44 (line in Coconut source)


@do  #49 (line in Coconut source)
@_coconut_lazy_annotated  #50 (line in Coconut source)
async def solutions(puzzle: Grid) -> State[SAT, _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut.typing.Sequence[Bit]]]]:  #50 (line in Coconut source)
    """What's true of a solution. Each cell has a Bit for each digit that it could have."""  #51 (line in Coconut source)
    bits = await mapM(const(exists(Bit)), range(9**3))  #52 (line in Coconut source)
    grid = [list(groupsof(9, row)) for row in groupsof(9**2, bits)]  #53 (line in Coconut source)
    await mapM_(_coconut_base_compose(or_, (assert_, 0, False)), [cell for row in grid for cell in row])  #54 (line in Coconut source)
    await mapM_(assert_, [  #55 (line in Coconut source)
        ~(x & y)  #56 (line in Coconut source)
        for group in _GROUPS  #57 (line in Coconut source)
        for (i, j), (k, m) in combinations(group, 2)  #58 (line in Coconut source)
        for x, y in zip(grid[i][j], grid[k][m])])  #59 (line in Coconut source)
    await mapM_(assert_, [  #61 (line in Coconut source)
        cell[digit - 1]  #62 (line in Coconut source)
        for row, digits in zip(grid, puzzle)  #63 (line in Coconut source)
        for cell, digit in zip(row, digits)  #64 (line in Coconut source)
        if digit])  #65 (line in Coconut source)
    return pure(grid)  #67 (line in Coconut source)



@do  #70 (line in Coconut source)
@_coconut_lazy_annotated  #71 (line in Coconut source)
async def another(puzzle: Grid, known: Grid) -> State[SAT, _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut.typing.Sequence[Bit]]]]:  #71 (line in Coconut source)
    """A solution that isn't the one that we know."""  #72 (line in Coconut source)
    grid = await solutions(puzzle)  #73 (line in Coconut source)
    await assert_(or_([  #74 (line in Coconut source)
        ~cell[digit - 1]  #75 (line in Coconut source)
        for row, digits in zip(grid, known)  #76 (line in Coconut source)
        for cell, digit in zip(row, digits)]))  #77 (line in Coconut source)
    return pure(grid)  #79 (line in Coconut source)



@do  #82 (line in Coconut source)
@_coconut_lazy_annotated  #83 (line in Coconut source)
async def solved(problem: State[SAT, _coconut.typing.Sequence[_coconut.typing.Sequence[_coconut.typing.Sequence[Bit]]]]) -> IO[Maybe[Grid]]:  #83 (line in Coconut source)
    _, found = await solveWith(cdcl, problem)  #84 (line in Coconut source)
    return pure(  #85 (line in Coconut source)
        found.__fmap__(lambda grid: [[cell.index(True) + 1 for cell in row] for row in grid]))  #86 (line in Coconut source)



if TYPE_CHECKING:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def verdict(found: Maybe[Grid], other: Maybe[Grid]) -> str:  #90 (line in Coconut source)
        """What to say about a solution and another one."""  #90 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #90 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #90 (line in Coconut source)
                pass  #90 (line in Coconut source)
            elif _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #90 (line in Coconut source)
                _coconut.match_unhandled(found)  #90 (line in Coconut source)
                if _coconut.isinstance(other, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(other, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #90 (line in Coconut source)
                    pass  #90 (line in Coconut source)
                else:  #90 (line in Coconut source)
                    _coconut.match_must_be_total(other)  #90 (line in Coconut source)
            else:  #90 (line in Coconut source)
                _coconut.match_must_be_total(found)  #90 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #99 (line in Coconut source)
        if _coconut.isinstance(found, Just) and _coconut.isinstance(other, Just):  #93 (line in Coconut source)
            _coconut_case_grid_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #93 (line in Coconut source)
            _coconut_case_other_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(other))[0]  #93 (line in Coconut source)
            return (pretty(_coconut_case_grid_0)  #94 (line in Coconut source)
                + "\nThis isn't the only solution. Another one is\n\n"  #95 (line in Coconut source)
                + pretty(_coconut_case_other_0))  #96 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #98 (line in Coconut source)
        if _coconut.isinstance(found, Just) and _coconut.is_instance(other, _coconut_case_instance_0):  #98 (line in Coconut source)
            _coconut_case_grid_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #98 (line in Coconut source)
            return pretty(_coconut_case_grid_1)  #98 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #99 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_1):  #99 (line in Coconut source)
            return "There's no solution.\n"  #99 (line in Coconut source)


        raise _coconut.NotImplementedError  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    @_coconut_match_params('2 found, other', {"found": 'Maybe[Grid]', "other": 'Maybe[Grid]', "return": 'str'})  #90 (line in Coconut source)
    def verdict(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
        """What to say about a solution and another one."""  #90 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        if not TYPE_CHECKING:  #90 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #90 (line in Coconut source)
        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if not TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #93 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #93 (line in Coconut source)
                if _coconut_match_args_len == 2:  #93 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #93 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #93 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #93 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_3 is not None):  #93 (line in Coconut source)
                            _coconut_match_set_name_grid = _coconut_match_temp_0[0]  #93 (line in Coconut source)
                            _coconut_match_set_name_other = _coconut_match_temp_3[0]  #93 (line in Coconut source)
                            if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                _coconut_match_check_0 = True  #93 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #93 (line in Coconut source)
                            _coconut_match_check_0 = None  #93 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Just, 'Just', 1, ())  #93 (line in Coconut source)
                if _coconut_match_check_0:  #93 (line in Coconut source)
                    grid = _coconut_match_set_name_grid  #93 (line in Coconut source)
                    other = _coconut_match_set_name_other  #93 (line in Coconut source)

                    return (pretty(grid)  #94 (line in Coconut source)
                        + "\nThis isn't the only solution. Another one is\n\n"  #95 (line in Coconut source)
                        + pretty(other))  #96 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #98 (line in Coconut source)
                if _coconut_match_args_len == 2:  #98 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #98 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[1]  #98 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)))) and (_coconut.isinstance(_coconut_match_temp_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #98 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #98 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                        if (_coconut_match_temp_6 is not None) and (_coconut_match_temp_7 is not None):  #98 (line in Coconut source)
                            _coconut_match_set_name_grid = _coconut_match_temp_6[0]  #98 (line in Coconut source)
                            if not _coconut_match_kwargs:  #98 (line in Coconut source)
                                _coconut_match_check_0 = True  #98 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #98 (line in Coconut source)
                            _coconut_match_check_0 = None  #98 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #98 (line in Coconut source)
                if _coconut_match_check_0:  #98 (line in Coconut source)
                    grid = _coconut_match_set_name_grid  #98 (line in Coconut source)

                    return _coconut_tail_call_of(pretty)(grid)  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_args_len == 2:  #99 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #99 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #99 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #99 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #99 (line in Coconut source)
                        if not _coconut_match_kwargs:  #99 (line in Coconut source)
                            _coconut_match_check_0 = True  #99 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #99 (line in Coconut source)
                        _coconut_match_check_0 = None  #99 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, Nothing, 'Nothing', 0, ())  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)

                return "There's no solution.\n"  #99 (line in Coconut source)



        if not _coconut_match_check_0:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def verdict', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #90 (line in Coconut source)




@do  #102 (line in Coconut source)
@_coconut_lazy_annotated  #103 (line in Coconut source)
async def report(puzzle: Grid) -> IO[str]:  #103 (line in Coconut source)
    """What to say about a puzzle."""  #104 (line in Coconut source)
    _coconut_case_match_to_0 = await solved(solutions(puzzle))  #105 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #106 (line in Coconut source)
        _coconut_match_set_name_grid = _coconut.unmatched  #106 (line in Coconut source)
        grid = _coconut.unmatched  #106 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #106 (line in Coconut source)
        _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        if _coconut_match_temp_10 is not None:  #106 (line in Coconut source)
            _coconut_match_set_name_grid = _coconut_match_temp_10[0]  #106 (line in Coconut source)
            _coconut_case_match_check_0 = True  #106 (line in Coconut source)
    if _coconut_case_match_check_0:  #106 (line in Coconut source)
        grid = _coconut_match_set_name_grid  #106 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #106 (line in Coconut source)
        return solved(another(puzzle, grid)).__fmap__(_coconut_partial(verdict, Just(grid)))  #107 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #108 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #108 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #108 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #108 (line in Coconut source)
                _coconut_case_match_check_0 = True  #108 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #108 (line in Coconut source)
            return pure(verdict(nothing, nothing))  #109 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #105 (line in Coconut source)
        if TYPE_CHECKING:  #105 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #105 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #105 (line in Coconut source)
                _coconut.match_already_handled()  #105 (line in Coconut source)
            else:  #105 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #105 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #105 (line in Coconut source)


@do  #112 (line in Coconut source)
@_coconut_lazy_annotated  #113 (line in Coconut source)
async def main() -> IO[Unit]:  #113 (line in Coconut source)
    args = await getArgs  #114 (line in Coconut source)
    name = await getProgName  #115 (line in Coconut source)
    path = await (pure(args[0]) if len(args) == 1 else die(f"usage: {name} puzzle.txt"))  #116 (line in Coconut source)
    puzzle = parse(await readFile(path))  #117 (line in Coconut source)
    return putStr(await report(puzzle)) if puzzle is not None else (  #118 (line in Coconut source)
        die("a puzzle has 81 cells: digits, and dots for the empty ones"))  #119 (line in Coconut source)



if __name__ == "__main__":  #123 (line in Coconut source)
    unIO(main())  #124 (line in Coconut source)


__all__ = [  #127 (line in Coconut source)
    "parse",  #128 (line in Coconut source)
    "pretty",  #129 (line in Coconut source)
    "solutions",  #130 (line in Coconut source)
    "another",  #131 (line in Coconut source)
    "solved",  #132 (line in Coconut source)
    "verdict",  #133 (line in Coconut source)
    "report",  #134 (line in Coconut source)
    "main"]  #135 (line in Coconut source)
