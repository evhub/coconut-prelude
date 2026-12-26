#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x15e9858c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Clay/Pseudo.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Clay.Pseudo (from the clay package): pseudo-classes and pseudo-elements, as refinements: a & hover.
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



from prelude.Clay.Render import renderRefinement  #5 (line in Coconut source)
from prelude.Clay.Render import renderSelector  #5 (line in Coconut source)
from prelude.Clay.Selector import func  #6 (line in Coconut source)
from prelude.Clay.Selector import Refined  #6 (line in Coconut source)
from prelude.Clay.Selector import Refinement  #6 (line in Coconut source)
from prelude.Clay.Selector import refinementFromText  #6 (line in Coconut source)

#: after, before, firstLetter, firstLine, selection, backdrop :: Refinement
after: Refinement = refinementFromText("::after")  #9 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #9 (line in Coconut source)
before: Refinement = refinementFromText("::before")  #10 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #10 (line in Coconut source)
firstLetter: Refinement = refinementFromText("::first-letter")  #11 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #11 (line in Coconut source)
firstLine: Refinement = refinementFromText("::first-line")  #12 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #12 (line in Coconut source)
selection: Refinement = refinementFromText("::selection")  #13 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #13 (line in Coconut source)
backdrop: Refinement = refinementFromText("::backdrop")  #14 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #14 (line in Coconut source)

#: link, visited, active, hover, focus, firstChild, lastChild :: Refinement
link: Refinement = refinementFromText(":link")  #17 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #17 (line in Coconut source)
visited: Refinement = refinementFromText(":visited")  #18 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #18 (line in Coconut source)
active: Refinement = refinementFromText(":active")  #19 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #19 (line in Coconut source)
hover: Refinement = refinementFromText(":hover")  #20 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #20 (line in Coconut source)
focus: Refinement = refinementFromText(":focus")  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)
firstChild: Refinement = refinementFromText(":first-child")  #22 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #22 (line in Coconut source)
lastChild: Refinement = refinementFromText(":last-child")  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)

#: checked, default_, disabled, empty, enabled, firstOfType, indeterminate, inRange,
#:     invalid, lastOfType, onlyChild, onlyOfType, optional, outOfRange, required, root,
#:     target, valid :: Refinement
checked: Refinement = refinementFromText(":checked")  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)
default_: Refinement = refinementFromText(":default")  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #29 (line in Coconut source)
disabled: Refinement = refinementFromText(":disabled")  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)
empty: Refinement = refinementFromText(":empty")  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)
enabled: Refinement = refinementFromText(":enabled")  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)
firstOfType: Refinement = refinementFromText(":first-of-type")  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)
indeterminate: Refinement = refinementFromText(":indeterminate")  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)
inRange: Refinement = refinementFromText(":in-range")  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
invalid: Refinement = refinementFromText(":invalid")  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)
lastOfType: Refinement = refinementFromText(":last-of-type")  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
onlyChild: Refinement = refinementFromText(":only-child")  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)
onlyOfType: Refinement = refinementFromText(":only-of-type")  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)
optional: Refinement = refinementFromText(":optional")  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
outOfRange: Refinement = refinementFromText(":out-of-range")  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)
required: Refinement = refinementFromText(":required")  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)
root: Refinement = refinementFromText(":root")  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)
target: Refinement = refinementFromText(":target")  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)
valid: Refinement = refinementFromText(":valid")  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def lang(n: str) -> Refinement:  #48 (line in Coconut source)
    """
    lang :: Text -> Refinement
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(func)("lang", [n,])  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lang)  #48 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def nthChild(n: str) -> Refinement:  #55 (line in Coconut source)
    """
    nthChild :: Text -> Refinement
    -- a & nthChild("2n+1")
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(func)("nth-child", [n,])  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nthChild)  #55 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def nthLastChild(n: str) -> Refinement:  #63 (line in Coconut source)
    """
    nthLastChild :: Text -> Refinement
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(func)("nth-last-child", [n,])  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nthLastChild)  #63 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def nthLastOfType(n: str) -> Refinement:  #70 (line in Coconut source)
    """
    nthLastOfType :: Text -> Refinement
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(func)("nth-last-of-type", [n,])  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nthLastOfType)  #70 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def nthOfType(n: str) -> Refinement:  #77 (line in Coconut source)
    """
    nthOfType :: Text -> Refinement
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(func)("nth-of-type", [n,])  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nthOfType)  #77 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    def not_(r: Refined) -> Refinement:  #84 (line in Coconut source)
        """
    not :: Not a => a -> Refinement
    -- isn't what a selector or a refinement says: input & not_(checked)
    """  #84 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(Refinement, _coconut.typing.cast(Refinement, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #90 (line in Coconut source)
        if _coconut.is_instance(r, _coconut_case_instance_0):  #90 (line in Coconut source)
            _coconut_case_r_0 = r  #90 (line in Coconut source)
            return func("not", renderRefinement(_coconut_case_r_0))  #90 (line in Coconut source)
        s = r  #91 (line in Coconut source)
        return func("not", [renderSelector(s),])  #91 (line in Coconut source)


else:  #84 (line in Coconut source)
    @_coconut_tco  #84 (line in Coconut source)
    @_coconut_match_params('0 r', {"r": 'Refined', "return": 'Refinement'})  #84 (line in Coconut source)
    def not_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #84 (line in Coconut source)
        """
    not :: Not a => a -> Refinement
    -- isn't what a selector or a refinement says: input & not_(checked)
    """  #84 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #84 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #84 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #84 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #84 (line in Coconut source)
        if not _coconut_match_check_0:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("r" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("r")  #90 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, Refinement):  #90 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_match_temp_0  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                r = _coconut_match_set_name_r  #90 (line in Coconut source)

                return _coconut_tail_call_of(func)("not", renderRefinement(r))  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #91 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_1  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_match_check_0:  #91 (line in Coconut source)
                s = _coconut_match_set_name_s  #91 (line in Coconut source)

                return _coconut_tail_call_of(func)("not", [renderSelector(s),])  #91 (line in Coconut source)



        if _coconut_match_check_0 is False:  #84 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def not_', _coconut_match_args, _coconut_match_kwargs)  #84 (line in Coconut source)




__all__ = [  #94 (line in Coconut source)
    "after",  #95 (line in Coconut source)
    "before",  #96 (line in Coconut source)
    "firstLetter",  #97 (line in Coconut source)
    "firstLine",  #98 (line in Coconut source)
    "selection",  #99 (line in Coconut source)
    "backdrop",  #100 (line in Coconut source)
    "link",  #101 (line in Coconut source)
    "visited",  #102 (line in Coconut source)
    "active",  #103 (line in Coconut source)
    "hover",  #104 (line in Coconut source)
    "focus",  #105 (line in Coconut source)
    "firstChild",  #106 (line in Coconut source)
    "lastChild",  #107 (line in Coconut source)
    "checked",  #108 (line in Coconut source)
    "default_",  #109 (line in Coconut source)
    "disabled",  #110 (line in Coconut source)
    "empty",  #111 (line in Coconut source)
    "enabled",  #112 (line in Coconut source)
    "firstOfType",  #113 (line in Coconut source)
    "indeterminate",  #114 (line in Coconut source)
    "inRange",  #115 (line in Coconut source)
    "invalid",  #116 (line in Coconut source)
    "lastOfType",  #117 (line in Coconut source)
    "onlyChild",  #118 (line in Coconut source)
    "onlyOfType",  #119 (line in Coconut source)
    "optional",  #120 (line in Coconut source)
    "outOfRange",  #121 (line in Coconut source)
    "required",  #122 (line in Coconut source)
    "root",  #123 (line in Coconut source)
    "target",  #124 (line in Coconut source)
    "valid",  #125 (line in Coconut source)
    "lang",  #126 (line in Coconut source)
    "nthChild",  #127 (line in Coconut source)
    "nthLastChild",  #128 (line in Coconut source)
    "nthLastOfType",  #129 (line in Coconut source)
    "nthOfType",  #130 (line in Coconut source)
    "not_"]  #131 (line in Coconut source)
