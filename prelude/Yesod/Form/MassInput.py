#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xadd652ca

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Yesod/Form/MassInput.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Form.MassInput: a field for any number of things, each with a form of its
own, and checkboxes to add another one and to take any of them out.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.foldable import sequenceA  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import RWST  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import get  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import modify  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import put  #20 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #21 (line in Coconut source)
from prelude.Text.Blaze.Html import Html  #22 (line in Coconut source)
from prelude.Text.Blaze.Html import toHtml  #22 (line in Coconut source)
from prelude.Yesod.Core.Handler import newIdent  #23 (line in Coconut source)
from prelude.Yesod.Core.Types import WidgetFor  #24 (line in Coconut source)
from prelude.Yesod.Core.Types import liftHandler  #24 (line in Coconut source)
from prelude.Yesod.Core.Widget import whamlet  #25 (line in Coconut source)
from prelude.Yesod.Form.Fields import checkBoxField  #26 (line in Coconut source)
from prelude.Yesod.Form.Functions import aFormToForm  #27 (line in Coconut source)
from prelude.Yesod.Form.Functions import areq  #27 (line in Coconut source)
from prelude.Yesod.Form.Functions import askParams  #27 (line in Coconut source)
from prelude.Yesod.Form.Functions import formToAForm  #27 (line in Coconut source)
from prelude.Yesod.Form.Functions import newFormIdent  #27 (line in Coconut source)
from prelude.Yesod.Form.Types import AForm  #34 (line in Coconut source)
from prelude.Yesod.Form.Types import Enctype  #34 (line in Coconut source)
from prelude.Yesod.Form.Types import Env  #34 (line in Coconut source)
from prelude.Yesod.Form.Types import FieldSettings  #34 (line in Coconut source)
from prelude.Yesod.Form.Types import FieldView  #34 (line in Coconut source)
from prelude.Yesod.Form.Types import FormEnv  #34 (line in Coconut source)
from prelude.Yesod.Form.Types import FormResult  #34 (line in Coconut source)
from prelude.Yesod.Form.Types import FormSuccess  #34 (line in Coconut source)
from prelude.Yesod.Form.Types import IntCons  #34 (line in Coconut source)
from prelude.Yesod.Form.Types import Ints  #34 (line in Coconut source)
from prelude.Yesod.Form.Types import IntSingle  #34 (line in Coconut source)
from prelude.Yesod.Form.Types import MForm  #34 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgDelete  #34 (line in Coconut source)

if TYPE_CHECKING:  #50 (line in Coconut source)
    _Widget = _coconut.TypeAliasType("_Widget", 'WidgetFor[T.Any, Unit]')  # type: _coconut.typing.TypeAlias  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _Widget = _coconut_type_alias('_Widget', 'WidgetFor[T.Any, Unit]', _coconut.globals())  #50 (line in Coconut source)

if TYPE_CHECKING:  #51 (line in Coconut source)
    _Row = _coconut.TypeAliasType("_Row", 'Either[_Widget, (_coconut.typing.Tuple[FormResult[T.Any], _coconut.typing.Sequence[FieldView]])]')  # type: _coconut.typing.TypeAlias  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    _Row = _coconut_type_alias('_Row', 'Either[_Widget, (_coconut.typing.Tuple[FormResult[T.Any], _coconut.typing.Sequence[FieldView]])]', _coconut.globals())  #51 (line in Coconut source)


# the names of the fields inside another one start anew, with its own number
#  after them

_down: MForm[T.Any, Unit] = modify(lambda ints: IntCons(0, ints))  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)


if TYPE_CHECKING:  #59 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def _outside_of(ints: Ints) -> Ints:  #59 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #59 (line in Coconut source)
            if _coconut.isinstance(ints, _coconut.unhandled_data_type(IntCons, 2)[0] or IntCons) or _coconut.isinstance(ints, _coconut.unhandled_data_type(IntSingle, 1)[0] or IntSingle):  #59 (line in Coconut source)
                pass  #59 (line in Coconut source)
            else:  #59 (line in Coconut source)
                _coconut.match_must_be_total(ints)  #59 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, IntCons, 'IntCons', 2)  # type: _coconut_matched_fields  #61 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, IntSingle, 'IntSingle', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
        if _coconut.isinstance(ints, IntCons):  #61 (line in Coconut source)
            rest = _coconut.data_fields_tuple(_coconut.fields_of(IntCons)(ints))[1]  #61 (line in Coconut source)
            return rest  #61 (line in Coconut source)
        if _coconut.isinstance(ints, IntSingle):  #62 (line in Coconut source)
            return error("up on IntSingle")  #62 (line in Coconut source)


        raise _coconut.NotImplementedError  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    @_coconut_match_params('1 ints', {"ints": 'Ints', "return": 'Ints'})  #59 (line in Coconut source)
    def _outside_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #59 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #59 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #59 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #59 (line in Coconut source)
        if not _coconut_match_check_0:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, IntCons if TYPE_CHECKING or _coconut_type(IntCons) is _coconut_type else _coconut_checkable(IntCons)):  #61 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, IntCons, 'IntCons', 2)  # type: _coconut_matched_fields  #61 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #61 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #61 (line in Coconut source)
                        _coconut_match_check_0 = None  #61 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, IntCons, 'IntCons', 2, ())  #61 (line in Coconut source)
            if _coconut_match_check_0:  #61 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #61 (line in Coconut source)

                return rest  #61 (line in Coconut source)

        if not _coconut_match_check_0:  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, IntSingle if TYPE_CHECKING or _coconut_type(IntSingle) is _coconut_type else _coconut_checkable(IntSingle)):  #62 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, IntSingle, 'IntSingle', 1)  # type: _coconut_matched_fields  #62 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #62 (line in Coconut source)
                        _coconut_match_check_0 = None  #62 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, IntSingle, 'IntSingle', 1, ())  #62 (line in Coconut source)
            if _coconut_match_check_0:  #62 (line in Coconut source)

                return _coconut_tail_call_of(error)("up on IntSingle")  #62 (line in Coconut source)



        if not _coconut_match_check_0:  #59 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _outside_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #59 (line in Coconut source)




@do  #65 (line in Coconut source)
@_coconut_lazy_annotated  #66 (line in Coconut source)
async def _go_up() -> RWST[FormEnv, Enctype, Ints, T.Any, Unit]:  #66 (line in Coconut source)
    await put(_outside_of(await get))  #67 (line in Coconut source)
    await newFormIdent  #68 (line in Coconut source)
    return RWST.__pure__(())  #69 (line in Coconut source)



_up = _go_up()  #72 (line in Coconut source)

_LIST = """
$newline never
^{rows}
<p>
    $forall widget <- deleted
        ^{widget}
    <input .count type=hidden name=#{countName} value=#{count}>
    <input type=checkbox name=#{addName}>
    Add another row
"""  #83 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def inputList(  #86 (line in Coconut source)
    label: _coconut.typing.Union[Html, str],  #87 (line in Coconut source)
    show_rows: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut.typing.Sequence[FieldView]]], _Widget],  #88 (line in Coconut source)
    single: _coconut.typing.Callable[[Maybe[_coconut_typevar_A_0]], AForm[T.Any, _coconut_typevar_A_0]],  #89 (line in Coconut source)
    default: Maybe[_coconut.typing.Sequence[_coconut_typevar_A_0]]=nothing  #90 (line in Coconut source)
    ) -> AForm[T.Any, _coconut.typing.Sequence[_coconut_typevar_A_0]]:  #91 (line in Coconut source)
    """
    inputList ::
        (xml ~ WidgetFor site (), RenderMessage site FormMessage)
        => Html -> ([[FieldView site]] -> xml) -> (Maybe a -> AForm (HandlerFor site) a)
        -> Maybe [a] -> AForm (HandlerFor site) [a]
    -- how to show all of the forms is massDivs or massTable
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(formToAForm)(_input_list(toHtml(label), show_rows, single, default))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inputList)  #86 (line in Coconut source)


@do  #102 (line in Coconut source)
@_coconut_lazy_annotated  #103 (line in Coconut source)
async def _input_list(  #103 (line in Coconut source)
    label: Html,  #104 (line in Coconut source)
    show_rows: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut.typing.Sequence[FieldView]]], _Widget],  #105 (line in Coconut source)
    single: _coconut.typing.Callable[[Maybe[T.Any]], AForm[T.Any, T.Any]],  #106 (line in Coconut source)
    default: Maybe[_coconut.typing.Sequence[T.Any]]  #107 (line in Coconut source)
    ) -> RWST[FormEnv, Enctype, Ints, T.Any, (_coconut.typing.Tuple[FormResult[T.Any], _coconut.typing.Sequence[FieldView]])]:  #108 (line in Coconut source)
    ident_ = await liftHandler(newIdent)  #109 (line in Coconut source)
    await _down  #110 (line in Coconut source)
    count_name = await newFormIdent  #111 (line in Coconut source)
    add_name = await newFormIdent  #112 (line in Coconut source)
    values = _values(await askParams, count_name, add_name, default)  #113 (line in Coconut source)
    rows = [await _with_delete(single(x)) for x in values]  #114 (line in Coconut source)
    await _up  #115 (line in Coconut source)
    kept = [row.x for row in rows if (isinstance)(row, Right)]  #116 (line in Coconut source)
    return RWST.__pure__((  #117 (line in Coconut source)
        sequenceA([result for result, _ in kept]) if kept else FormSuccess([]),  #118 (line in Coconut source)
        [FieldView(  #119 (line in Coconut source)
            fvLabel=label,  #120 (line in Coconut source)
            fvTooltip=nothing,  #121 (line in Coconut source)
            fvId=ident_,  #122 (line in Coconut source)
            fvInput=whamlet(  #123 (line in Coconut source)
                _LIST,  #124 (line in Coconut source)
                rows=show_rows([views for _, views in kept]),  #125 (line in Coconut source)
                deleted=[row.x for row in rows if (isinstance)(row, Left)],  #126 (line in Coconut source)
                countName=count_name,  #127 (line in Coconut source)
                count=len(values),  #128 (line in Coconut source)
                addName=add_name),  #129 (line in Coconut source)
            fvErrors=nothing,  #131 (line in Coconut source)
            fvRequired=False),]))  #132 (line in Coconut source)



if TYPE_CHECKING:  #137 (line in Coconut source)
    def _values(params: Maybe[Env], count_name: str, add_name: str, default: Maybe[_coconut.typing.Sequence[T.Any]]) -> _coconut.typing.Sequence[Maybe[T.Any]]:  #137 (line in Coconut source)
        """What's in the list at first, or as many of Nothing as there were."""  #137 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        if _coconut.isinstance(params, Just):  #145 (line in Coconut source)
            env = _coconut.data_fields_tuple(_coconut.fields_of(Just)(params))[0]  #145 (line in Coconut source)
            return [nothing,] * (_number(env.get(count_name, [])) + int(add_name in env))  #146 (line in Coconut source)
        return [Just(x) for x in fromMaybe([], default)]  #147 (line in Coconut source)


#: -- (Haskell takes any number, which could be one too large to ever finish)
else:  #137 (line in Coconut source)
    @_coconut_match_params('1 params, count_name, add_name, default', {"params": 'Maybe[Env]', "count_name": 'str', "add_name": 'str', "default": 'Maybe[_coconut.typing.Sequence[T.Any]]', "return": '_coconut.typing.Sequence[Maybe[T.Any]]'})  #137 (line in Coconut source)
    def _values(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #137 (line in Coconut source)
        """What's in the list at first, or as many of Nothing as there were."""  #137 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #137 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #137 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #137 (line in Coconut source)
        if not _coconut_match_check_1:  #145 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("count_name" not in _coconut_match_kwargs) and ("add_name" not in _coconut_match_kwargs):  #145 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #145 (line in Coconut source)
                _coconut_match_set_name_count_name = _coconut_match_args[1]  #145 (line in Coconut source)
                _coconut_match_set_name_add_name = _coconut_match_args[2]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #145 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #145 (line in Coconut source)
                        _coconut_match_set_name_env = _coconut_match_temp_5[0]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_1 = True  #145 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #145 (line in Coconut source)
                        _coconut_match_check_1 = None  #145 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #145 (line in Coconut source)
            if _coconut_match_check_1:  #145 (line in Coconut source)
                env = _coconut_match_set_name_env  #145 (line in Coconut source)
                count_name = _coconut_match_set_name_count_name  #145 (line in Coconut source)
                add_name = _coconut_match_set_name_add_name  #145 (line in Coconut source)

                return [nothing,] * (_number(env.get(count_name, [])) + int(add_name in env))  #146 (line in Coconut source)

        if not _coconut_match_check_1:  #147 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("default" in _coconut_match_kwargs)):  #147 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("default")  #147 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_temp_6  #147 (line in Coconut source)
                if not _coconut_match_kwargs:  #147 (line in Coconut source)
                    _coconut_match_check_1 = True  #147 (line in Coconut source)
            if _coconut_match_check_1:  #147 (line in Coconut source)
                default = _coconut_match_set_name_default  #147 (line in Coconut source)

                return [Just(x) for x in fromMaybe([], default)]  #147 (line in Coconut source)




        if not _coconut_match_check_1:  #137 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _values', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #137 (line in Coconut source)




_MOST_ROWS = 10000  #151 (line in Coconut source)


if TYPE_CHECKING:  #154 (line in Coconut source)
    def _number(sent: _coconut.typing.Sequence[str]) -> int:  #154 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((sent,)))  #156 (line in Coconut source)
        _coconut_case_item_0 = sent  #156 (line in Coconut source)
        if _coconut.bool():  #156 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #156 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) >= 1  #156 (line in Coconut source)
            s = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #156 (line in Coconut source)
            if s.isascii() and s.isdigit() and len(s) < 10:  #156 (line in Coconut source)
                return min(int(s), _MOST_ROWS)  #157 (line in Coconut source)
        return 0  #158 (line in Coconut source)


else:  #154 (line in Coconut source)
    @_coconut_match_params('1 sent', {"sent": '_coconut.typing.Sequence[str]', "return": 'int'})  #154 (line in Coconut source)
    def _number(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #154 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
        if not _coconut_match_check_2:  #156 (line in Coconut source)
            if _coconut_match_args_len == 1:  #156 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #156 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #156 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_7) >= 1:  #156 (line in Coconut source)
                        _coconut_match_set_name_s = _coconut_match_temp_7[0]  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                s = _coconut_match_set_name_s  #156 (line in Coconut source)
                if s.isascii() and s.isdigit() and len(s) < 10:  #156 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #156 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([s, *_] if s.isascii() and s.isdigit() and len(s) < 10)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #156 (line in Coconut source)

                    return min(int(s), _MOST_ROWS)  #157 (line in Coconut source)
                else:  #156 (line in Coconut source)
                    _coconut_match_check_2 = False  #156 (line in Coconut source)

        if not _coconut_match_check_2:  #158 (line in Coconut source)
            if _coconut_match_args_len == 1:  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_2 = True  #158 (line in Coconut source)
            if _coconut_match_check_2:  #158 (line in Coconut source)

                return 0  #158 (line in Coconut source)



        if _coconut_match_check_2 is False:  #154 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _number', _coconut_match_args, _coconut_match_kwargs)  #154 (line in Coconut source)




@do  #161 (line in Coconut source)
@_coconut_lazy_annotated  #162 (line in Coconut source)
async def _with_delete(  #162 (line in Coconut source)
    form: AForm[T.Any, T.Any]  #163 (line in Coconut source)
    ) -> RWST[FormEnv, Enctype, Ints, T.Any, _Row]:  #164 (line in Coconut source)
    """One of the forms, unless it was deleted, which is noted in a hidden field."""  #165 (line in Coconut source)
    await _down  #166 (line in Coconut source)
    delete_name = await newFormIdent  #167 (line in Coconut source)
    sent = (await askParams).__fmap__(_coconut_forward_compose(_coconut.operator.methodcaller("get", delete_name, []), _coconut_attritemgetter(None, (False, (_coconut.slice(None, 1))))))  #168 (line in Coconut source)
    row = await (  #169 (line in Coconut source)
        RWST.__pure__(Left(whamlet(  #170 (line in Coconut source)
            "$newline never\n<input type=hidden name=#{name} value=yes>",  #171 (line in Coconut source)
            name=delete_name)))  #172 (line in Coconut source)
        if sent.__fmap__(list) == Just(["yes",])  #174 (line in Coconut source)
        else _row(delete_name, form))  #175 (line in Coconut source)
    await _up  #177 (line in Coconut source)
    return RWST.__pure__(row)  #178 (line in Coconut source)



@do  #181 (line in Coconut source)
@_coconut_lazy_annotated  #182 (line in Coconut source)
async def _row(  #182 (line in Coconut source)
    delete_name: str,  #183 (line in Coconut source)
    form: AForm[T.Any, T.Any]  #184 (line in Coconut source)
    ) -> RWST[FormEnv, Enctype, Ints, T.Any, _Row]:  #185 (line in Coconut source)
    _, delete = await aFormToForm(areq(  #186 (line in Coconut source)
        checkBoxField,  #187 (line in Coconut source)
        FieldSettings(MsgDelete(), fsName=Just(delete_name)),  #188 (line in Coconut source)
        Just(False)))  #189 (line in Coconut source)
    result, views = await aFormToForm(form)  #191 (line in Coconut source)
    return RWST.__pure__(Right((result, [*views, *delete])))  #192 (line in Coconut source)



_DIVS = """
$newline never
$forall views <- viewss
    <fieldset>
        $forall view <- views
            <div :fvRequired view:.required :not $ fvRequired view:.optional>
                <label for=#{fvId view}>#{fvLabel view}
                $maybe tt <- fvTooltip view
                    <div .tooltip>#{tt}
                ^{fvInput view}
                $maybe err <- fvErrors view
                    <div .errors>#{err}
"""  #207 (line in Coconut source)

_TABLE = """
$newline never
$forall views <- viewss
    <fieldset>
        <table>
            $forall view <- views
                <tr :fvRequired view:.required :not $ fvRequired view:.optional>
                    <td>
                        <label for=#{fvId view}>#{fvLabel view}
                        $maybe tt <- fvTooltip view
                            <div .tooltip>#{tt}
                    <td>^{fvInput view}
                    $maybe err <- fvErrors view
                        <td .errors>#{err}
"""  #223 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def massDivs(rows: _coconut.typing.Sequence[_coconut.typing.Sequence[FieldView]]) -> WidgetFor[T.Any, Unit]:  #226 (line in Coconut source)
    """
    massDivs :: [[FieldView site]] -> WidgetFor site ()
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(whamlet)(_DIVS, viewss=rows)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(massDivs)  #226 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def massTable(rows: _coconut.typing.Sequence[_coconut.typing.Sequence[FieldView]]) -> WidgetFor[T.Any, Unit]:  #233 (line in Coconut source)
    """
    massTable :: [[FieldView site]] -> WidgetFor site ()
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(whamlet)(_TABLE, viewss=rows)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(massTable)  #233 (line in Coconut source)


__all__ = [  #240 (line in Coconut source)
    "inputList",  #241 (line in Coconut source)
    "massDivs",  #242 (line in Coconut source)
    "massTable"]  #243 (line in Coconut source)
