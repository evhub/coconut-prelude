#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6425e6b3

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Graphics/UI/Threepenny/DragNDrop.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.UI.Threepenny.DragNDrop (the threepenny-gui package): elements that can
be dragged with the mouse, and dropped onto others.

    await (card |> set$(UI.draggable, True) |> set$(UI.dragData, "ace"))
    await set(UI.droppable, True, pile)
    await on(UI.drop, pile, data => ...)     # data is "ace"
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



import json as _json  #10 (line in Coconut source)

from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import attr  #13 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import bimapAttr  #13 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import mkWriteAttr  #13 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Core import WriteAttr  #13 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import domEvent  #14 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import Element  #14 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import UI  #14 (line in Coconut source)
from prelude.Graphics.UI.Threepenny.Internal import unsafeFromJSON  #14 (line in Coconut source)
from prelude.Reactive.Threepenny import Event  #17 (line in Coconut source)


#: type DragData = String
#: -- what a dragged element says to the one that it's dropped on
if TYPE_CHECKING:  #22 (line in Coconut source)
    DragData = _coconut.TypeAliasType("DragData", 'str')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    DragData = _coconut_type_alias('DragData', 'str', _coconut.globals())  #22 (line in Coconut source)



#: draggable :: WriteAttr Element Bool
draggable: WriteAttr[Element, bool] = bimapAttr(  #26 (line in Coconut source)
    (lambda on: "true" if on else "false"), ident, attr("draggable"))  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #26 (line in Coconut source)

#: dragData :: WriteAttr Element DragData
dragData: WriteAttr[Element, DragData] = bimapAttr(  #31 (line in Coconut source)
    (lambda data: f"event.dataTransfer.setData('dragData', {_json.dumps(data)})"),  #32 (line in Coconut source)
    ident,  #33 (line in Coconut source)
    attr("ondragstart"))  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)


@_coconut_tco  #38 (line in Coconut source)
def _set_droppable(on: bool, el: Element) -> UI[Unit]:  #38 (line in Coconut source)
    handler = "event.preventDefault()" if on else ""  #39 (line in Coconut source)
    return _coconut_tail_call_of(attr("ondragover").set_(handler, el).__bind__)(  #40 (line in Coconut source)
        lambda _: attr("ondrop").set_(handler, el))  #41 (line in Coconut source)


#: droppable :: WriteAttr Element Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_droppable)  #38 (line in Coconut source)


droppable: WriteAttr[Element, bool] = mkWriteAttr(_set_droppable)  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)


if TYPE_CHECKING:  #49 (line in Coconut source)
    def _dragged(x: _coconut.typing.Sequence[str]) -> DragData:  #49 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((x,)))  #51 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.abc.Sequence) and not _coconut.isinstance(x, (_coconut.str, _coconut.bytes)) and _coconut.len(x) == 1:  #51 (line in Coconut source)
            s = x[0]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            return s  #51 (line in Coconut source)
        return ""  #52 (line in Coconut source)


else:  #49 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": '_coconut.typing.Sequence[str]', "return": 'DragData'})  #49 (line in Coconut source)
    def _dragged(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #51 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 1):  #51 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_0[0]  #51 (line in Coconut source)
                    if not _coconut_match_kwargs:  #51 (line in Coconut source)
                        _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
                s = _coconut_match_set_name_s  #51 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #51 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([s])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)

                return s  #51 (line in Coconut source)

        if not _coconut_match_check_0:  #52 (line in Coconut source)
            if _coconut_match_args_len == 1:  #52 (line in Coconut source)
                if not _coconut_match_kwargs:  #52 (line in Coconut source)
                    _coconut_match_check_0 = True  #52 (line in Coconut source)
            if _coconut_match_check_0:  #52 (line in Coconut source)

                return ""  #52 (line in Coconut source)



        if _coconut_match_check_0 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dragged', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




def _dragging(name: str) -> _coconut.typing.Callable[[Element], Event[DragData]]:  #55 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #56 (line in Coconut source)
    return lambda el: domEvent(name, el).__fmap__(_coconut_base_compose(_coconut_partial(unsafeFromJSON, _coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_0]), (_dragged, 0, False)))  #56 (line in Coconut source)


#: drag :: Element -> Event DragData
#: -- while an element is dragged. (Only drop has its data: browsers don't say it before that)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dragging)  #55 (line in Coconut source)


drag: _coconut.typing.Callable[[Element], Event[DragData]] = _dragging("drag")  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)

#: dragStart :: Element -> Event DragData
dragStart: _coconut.typing.Callable[[Element], Event[DragData]] = _dragging("dragstart")  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)

#: dragEnd :: Element -> Event DragData
dragEnd: _coconut.typing.Callable[[Element], Event[DragData]] = _dragging("dragend")  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)

#: dragEnter :: Element -> Event DragData
#: -- when a dragged element gets to this one
dragEnter: _coconut.typing.Callable[[Element], Event[DragData]] = _dragging("dragenter")  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)

#: dragOver :: Element -> Event DragData
#: -- again and again while one is over this one
dragOver: _coconut.typing.Callable[[Element], Event[DragData]] = _dragging("dragover")  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)

#: dragLeave :: Element -> Event DragData
dragLeave: _coconut.typing.Callable[[Element], Event[DragData]] = _dragging("dragleave")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)

#: drop :: Element -> Event DragData
#: -- when one is dropped on this one, which has to be droppable
drop: _coconut.typing.Callable[[Element], Event[DragData]] = _dragging("drop")  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)


__all__ = [  #85 (line in Coconut source)
    "DragData",  #86 (line in Coconut source)
    "draggable",  #87 (line in Coconut source)
    "dragData",  #88 (line in Coconut source)
    "droppable",  #89 (line in Coconut source)
    "drag",  #90 (line in Coconut source)
    "dragStart",  #91 (line in Coconut source)
    "dragEnd",  #92 (line in Coconut source)
    "dragEnter",  #93 (line in Coconut source)
    "dragOver",  #94 (line in Coconut source)
    "dragLeave",  #95 (line in Coconut source)
    "drop"]  #96 (line in Coconut source)
