#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2daab08c

# Compiled with Coconut version 3.4.0-post_dev113
# This file was compiled from ../../../../../prelude-source/Hakyll/Web/Template/Internal/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Web.Template.Internal (the hakyll package): templates, and filling them
in.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev113', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
from prelude.base.show import show  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import readFile  #10 (line in Coconut source)
from prelude.base.types import either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.Control.Monad import mapM  #12 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import cached  #13 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import getResourceBody  #13 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import getResourceString  #13 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import loadBody  #13 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import unsafeCompiler  #13 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import withErrorMessage  #13 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import asCompiler  #21 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilationFailure  #21 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import CompilationNoResult  #21 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import Compiler  #21 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerDebugEntries  #21 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerTry  #21 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import asIdentifier  #29 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import fromFilePath  #29 (line in Coconut source)
from prelude.Hakyll.Core.Identifier import Identifier  #29 (line in Coconut source)
from prelude.Hakyll.Core.Item import Item  #30 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import Context  #31 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import ContextField  #31 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import EmptyField  #31 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import ListField  #31 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import missingField  #31 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import StringField  #31 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Call  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Chunk  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Escaped  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Expr  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import For  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Ident  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import If  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import parseTemplateElemsFile  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import Partial  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import StringLiteral  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import TemplateElement  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import templateElems  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import TemplateExpr  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import TemplateKey  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import TrimL  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Element import TrimR  # NOQA (re-exported)  #39 (line in Coconut source)
from prelude.Hakyll.Web.Template.Internal.Trim import trim  #57 (line in Coconut source)


class Template(_coconut.NamedTuple("Template", [("tplElements", '_coconut.typing.Sequence[TemplateElement]'), ("tplOrigin", 'str')])):  #60 (line in Coconut source)
    """
    data Template = Template {tplElements :: [TemplateElement], tplOrigin :: FilePath}
    -- where it's from is for error messages
    """  #64 (line in Coconut source)

    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('tplElements', 'tplOrigin')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        tplElements: _coconut.typing.Sequence[TemplateElement]  #60 (line in Coconut source)
        tplOrigin: str  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tplElements, tplOrigin,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)

    @_coconut_tco  #66 (line in Coconut source)
    def __write__(self, path: str) -> IO[Unit]:  #66 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: ())  #66 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tplElements', 'tplOrigin'))  #66 (line in Coconut source)

def template(origin: str, elements: _coconut.typing.Sequence[TemplateElement]) -> Template:  #69 (line in Coconut source)
    """
    template :: FilePath -> [TemplateElement] -> Template
    """  #72 (line in Coconut source)
    return Template(trim(elements), origin)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(template)  #69 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def readTemplate(text: str) -> Template:  #76 (line in Coconut source)
    """
    readTemplate :: String -> Template
    """  #79 (line in Coconut source)
    _coconut_case_match_to_0 = parseTemplateElemsFile("{literal}", text)  #80 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #81 (line in Coconut source)
    if TYPE_CHECKING:  #81 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #81 (line in Coconut source)
        _coconut_match_set_name_elements = _coconut_sentinel  #81 (line in Coconut source)
        elements = _coconut_sentinel  #81 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #81 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #81 (line in Coconut source)
            _coconut_match_set_name_elements = _coconut_match_temp_0[0]  #81 (line in Coconut source)
            _coconut_case_match_check_0 = True  #81 (line in Coconut source)
    if _coconut_case_match_check_0:  #81 (line in Coconut source)
        elements = _coconut_match_set_name_elements  #81 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #81 (line in Coconut source)
        return _coconut_tail_call_of(template)("{literal}", elements)  #82 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #83 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_sentinel  #83 (line in Coconut source)
            message = _coconut_sentinel  #83 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #83 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #83 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #83 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_1[0]  #83 (line in Coconut source)
                _coconut_case_match_check_0 = True  #83 (line in Coconut source)
        if _coconut_case_match_check_0:  #83 (line in Coconut source)
            message = _coconut_match_set_name_message  #83 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #83 (line in Coconut source)
            raise ValueError(message)  #84 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #80 (line in Coconut source)
        if TYPE_CHECKING:  #80 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #80 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #80 (line in Coconut source)
                _coconut.match_already_handled()  #80 (line in Coconut source)
            else:  #80 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #80 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(readTemplate)  #76 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _compiled(name: Identifier, text: str) -> Compiler[Template]:  #87 (line in Coconut source)
    return _coconut_tail_call_of((either))(  #88 (line in Coconut source)
        Compiler.__fail__, _coconut_base_compose(_coconut_partial(template, show(name)), (Compiler.__pure__, 0, False)),  #89 (line in Coconut source)
        parseTemplateElemsFile(show(name), text))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compiled)  #87 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def compileTemplateItem(item: Item[str]) -> Compiler[Template]:  #93 (line in Coconut source)
    """
    compileTemplateItem :: Item String -> Compiler Template
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(_compiled)(item.itemIdentifier, item.itemBody)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compileTemplateItem)  #93 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def _compiled_item(item: Item[str]) -> Compiler[Item[Template]]:  #100 (line in Coconut source)
    return _coconut_tail_call_of(compileTemplateItem(item).__fmap__)(lambda found: Item(item.itemIdentifier, found))  #101 (line in Coconut source)


#: templateBodyCompiler :: Compiler (Item Template)
#: -- the file with the item's name, without its metadata
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compiled_item)  #100 (line in Coconut source)


templateBodyCompiler: Compiler[Item[Template]] = cached(  #106 (line in Coconut source)
    "Hakyll.Web.Template.templateBodyCompiler", getResourceBody.__bind__(_compiled_item))  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)

#: templateCompiler :: Compiler (Item Template)
templateCompiler: Compiler[Item[Template]] = cached(  #111 (line in Coconut source)
    "Hakyll.Web.Template.templateCompiler", getResourceString.__bind__(_compiled_item))  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def applyTemplate(  #116 (line in Coconut source)
    tpl: Template,  #117 (line in Coconut source)
    context: Context[_coconut_typevar_A_0],  #118 (line in Coconut source)
    item: Item[_coconut_typevar_A_0]  #119 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #120 (line in Coconut source)
    """
    applyTemplate :: Template -> Context a -> Item a -> Compiler (Item String)
    """  #123 (line in Coconut source)
    _coconut_where_name_0 = show(item.itemIdentifier)  #135 (line in Coconut source)


    return _coconut_tail_call_of(_filled(tpl.tplElements, context, item).__catchError__(  #124 (line in Coconut source)
        lambda errors: Compiler.__fail__(  #125 (line in Coconut source)
            "Hakyll.Web.Template.applyTemplate: Failed to "  #126 (line in Coconut source)
            + (  #127 (line in Coconut source)
                f"interpolate template in item {_coconut_where_name_0}" if tpl.tplOrigin ==  #128 (line in Coconut source)
                _coconut_where_name_0 else f"apply template {tpl.tplOrigin} to item {_coconut_where_name_0}")  #129 (line in Coconut source)
            + ":\n"  #131 (line in Coconut source)
            + ",\n".join(errors))  #132 (line in Coconut source)
        ).__fmap__)(lambda body: Item(item.itemIdentifier, body))  #134 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyTemplate)  #116 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _filled(  #138 (line in Coconut source)
    elements: _coconut.typing.Sequence[TemplateElement],  #139 (line in Coconut source)
    context: Context[T.Any],  #140 (line in Coconut source)
    item: Item[T.Any]  #141 (line in Coconut source)
    ) -> Compiler[str]:  #142 (line in Coconut source)
    return _coconut_tail_call_of(asCompiler(mapM(_coconut_complex_partial(_element, {1: context, 2: item}, 3, ()), elements)).__fmap__)("".join)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #138 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _expected(wanted: str, found: str, what: str) -> Compiler[T.Any]:  #146 (line in Coconut source)
    return _coconut_tail_call_of(Compiler.__fail__)(  #146 (line in Coconut source)
        f"Hakyll.Web.Template.applyTemplate: expected {wanted} but got {found} for {what}")  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_expected)  #146 (line in Coconut source)


if TYPE_CHECKING:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    def _element(element: TemplateElement, context: Context[T.Any], item: Item[T.Any]) -> Compiler[str]:  #151 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Chunk, 'Chunk', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Escaped, 'Escaped', 0)  # type: _coconut_matched_fields  #158 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Expr, 'Expr', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, If, 'If', 3)  # type: _coconut_matched_fields  #163 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, For, 'For', 3)  # type: _coconut_matched_fields  #170 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Partial, 'Partial', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        if _coconut.isinstance(element, Chunk):  #157 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(Chunk)(element))[0]  #157 (line in Coconut source)
            return Compiler.__pure__(text)  #157 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Escaped, _coconut.typing.cast(Escaped, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #158 (line in Coconut source)
        if _coconut.is_instance(element, _coconut_case_instance_0):  #158 (line in Coconut source)
            return Compiler.__pure__("$")  #158 (line in Coconut source)
        if _coconut.isinstance(element, Expr):  #159 (line in Coconut source)
            expr = _coconut.data_fields_tuple(_coconut.fields_of(Expr)(element))[0]  #159 (line in Coconut source)
            return withErrorMessage(  #159 (line in Coconut source)
                f"In expr '${show(expr)}$'",  #160 (line in Coconut source)
                _text_of(f"expr '${show(expr)}$'", expr, context, item))  #161 (line in Coconut source)
        if _coconut.isinstance(element, If):  #163 (line in Coconut source)
            condition = _coconut.data_fields_tuple(_coconut.fields_of(If)(element))[0]  #163 (line in Coconut source)
            _coconut_case_body_0 = _coconut.data_fields_tuple(_coconut.fields_of(If)(element))[1]  #163 (line in Coconut source)
            otherwise = _coconut.data_fields_tuple(_coconut.fields_of(If)(element))[2]  #163 (line in Coconut source)
            return compilerTry(_value_of(condition, context, item)).__bind__(_coconut_lambda_partial(either,  #164 (line in Coconut source)
                lambda errors: _tell_failure(condition, errors).__bind__(lambda _: (maybe)(  #165 (line in Coconut source)
                    Compiler.__pure__(""), _coconut_complex_partial(_filled, {1: context, 2: item}, 3, ()), otherwise)),  #166 (line in Coconut source)
                lambda _: _filled(_coconut_case_body_0, context, item)))  #168 (line in Coconut source)
        if _coconut.isinstance(element, For):  #170 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(For)(element))[0]  #170 (line in Coconut source)
            _coconut_case_body_1 = _coconut.data_fields_tuple(_coconut.fields_of(For)(element))[1]  #170 (line in Coconut source)
            separator = _coconut.data_fields_tuple(_coconut.fields_of(For)(element))[2]  #170 (line in Coconut source)
            return withErrorMessage(  #170 (line in Coconut source)
                f"In expr '$for({show(items)})$'", _value_of(items, context, item)  #171 (line in Coconut source)
                ).__bind__(_coconut_partial(_each, show(items), _coconut_case_body_1, separator, context, item))  #172 (line in Coconut source)
        if _coconut.isinstance(element, Partial):  #173 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(Partial)(element))[0]  #173 (line in Coconut source)
            return withErrorMessage(  #173 (line in Coconut source)
                f"In expr '$partial({show(path)})$'",  #174 (line in Coconut source)
                _text_of(f"partial expr '{show(path)}'", path, context, item).__bind__(  #175 (line in Coconut source)
                    lambda found: withErrorMessage(  #176 (line in Coconut source)
                        f"In inclusion of '$partial({show(path)})$'",  #177 (line in Coconut source)
                        loadBody(fromFilePath(found)).__bind__(  #178 (line in Coconut source)
                            lambda tpl: applyTemplate(tpl, context, item).__fmap__(((lambda _coconut_obj: _coconut_obj.itemBody) if TYPE_CHECKING else _coconut.operator.attrgetter("itemBody")))))))  #179 (line in Coconut source)
        return Compiler.__fail__(  #184 (line in Coconut source)
            "Hakyll.Web.Template.applyTemplate: template not fully trimmed.")  #185 (line in Coconut source)


else:  #151 (line in Coconut source)
    @_coconut_tco  #151 (line in Coconut source)
    @_coconut_match_params('1 element, context, item', {"element": 'TemplateElement', "context": 'Context[T.Any]', "item": 'Item[T.Any]', "return": 'Compiler[str]'})  #151 (line in Coconut source)
    def _element(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #151 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #151 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #151 (line in Coconut source)
        if not _coconut_match_check_0:  #157 (line in Coconut source)
            if _coconut_match_args_len == 3:  #157 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #157 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Chunk):  #157 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Chunk, 'Chunk', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #157 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_3[0]  #157 (line in Coconut source)
                        if not _coconut_match_kwargs:  #157 (line in Coconut source)
                            _coconut_match_check_0 = True  #157 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #157 (line in Coconut source)
                        _coconut_match_check_0 = None  #157 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Chunk, 'Chunk', 1, ())  #157 (line in Coconut source)
            if _coconut_match_check_0:  #157 (line in Coconut source)
                text = _coconut_match_set_name_text  #157 (line in Coconut source)

                return _coconut_tail_call_of(Compiler.__pure__)(text)  #157 (line in Coconut source)

        if not _coconut_match_check_0:  #158 (line in Coconut source)
            if _coconut_match_args_len == 3:  #158 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #158 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Escaped):  #158 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Escaped, 'Escaped', 0)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #158 (line in Coconut source)
                        if not _coconut_match_kwargs:  #158 (line in Coconut source)
                            _coconut_match_check_0 = True  #158 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #158 (line in Coconut source)
                        _coconut_match_check_0 = None  #158 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, Escaped, 'Escaped', 0, ())  #158 (line in Coconut source)
            if _coconut_match_check_0:  #158 (line in Coconut source)

                return _coconut_tail_call_of(Compiler.__pure__)("$")  #158 (line in Coconut source)

        if not _coconut_match_check_0:  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #159 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("context" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("item" in _coconut_match_kwargs)):  #159 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #159 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("context")  #159 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("item")  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Expr):  #159 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_6, Expr, 'Expr', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_temp_7  #159 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_temp_8  #159 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #159 (line in Coconut source)
                        _coconut_match_set_name_expr = _coconut_match_temp_9[0]  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_0 = True  #159 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #159 (line in Coconut source)
                        _coconut_match_check_0 = None  #159 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, Expr, 'Expr', 1, ())  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)
                expr = _coconut_match_set_name_expr  #159 (line in Coconut source)
                context = _coconut_match_set_name_context  #159 (line in Coconut source)
                item = _coconut_match_set_name_item  #159 (line in Coconut source)

                return _coconut_tail_call_of(withErrorMessage)(  #159 (line in Coconut source)
                    f"In expr '${show(expr)}$'",  #160 (line in Coconut source)
                    _text_of(f"expr '${show(expr)}$'", expr, context, item))  #161 (line in Coconut source)

        if not _coconut_match_check_0:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #163 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("context" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("item" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #163 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("context")  #163 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("item")  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, If):  #163 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_10, If, 'If', 3)  # type: _coconut_matched_fields  #163 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_temp_11  #163 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_temp_12  #163 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #163 (line in Coconut source)
                        _coconut_match_set_name_condition = _coconut_match_temp_13[0]  #163 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_13[1]  #163 (line in Coconut source)
                        _coconut_match_set_name_otherwise = _coconut_match_temp_13[2]  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_0 = True  #163 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #163 (line in Coconut source)
                        _coconut_match_check_0 = None  #163 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_10, If, 'If', 3, ())  #163 (line in Coconut source)
            if _coconut_match_check_0:  #163 (line in Coconut source)
                condition = _coconut_match_set_name_condition  #163 (line in Coconut source)
                body = _coconut_match_set_name_body  #163 (line in Coconut source)
                otherwise = _coconut_match_set_name_otherwise  #163 (line in Coconut source)
                context = _coconut_match_set_name_context  #163 (line in Coconut source)
                item = _coconut_match_set_name_item  #163 (line in Coconut source)

                return _coconut_tail_call_of(compilerTry(_value_of(condition, context, item)).__bind__)(_coconut_lambda_partial(either,  #164 (line in Coconut source)
                    lambda errors: _tell_failure(condition, errors).__bind__(lambda _: (maybe)(  #165 (line in Coconut source)
                        Compiler.__pure__(""), _coconut_complex_partial(_filled, {1: context, 2: item}, 3, ()), otherwise)),  #166 (line in Coconut source)
                    lambda _: _filled(body, context, item)))  #168 (line in Coconut source)

        if not _coconut_match_check_0:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("context" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("item" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #170 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("context")  #170 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("item")  #170 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, For):  #170 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_14, For, 'For', 3)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_temp_15  #170 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_temp_16  #170 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #170 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_17[0]  #170 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_17[1]  #170 (line in Coconut source)
                        _coconut_match_set_name_separator = _coconut_match_temp_17[2]  #170 (line in Coconut source)
                        if not _coconut_match_kwargs:  #170 (line in Coconut source)
                            _coconut_match_check_0 = True  #170 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #170 (line in Coconut source)
                        _coconut_match_check_0 = None  #170 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, For, 'For', 3, ())  #170 (line in Coconut source)
            if _coconut_match_check_0:  #170 (line in Coconut source)
                items = _coconut_match_set_name_items  #170 (line in Coconut source)
                body = _coconut_match_set_name_body  #170 (line in Coconut source)
                separator = _coconut_match_set_name_separator  #170 (line in Coconut source)
                context = _coconut_match_set_name_context  #170 (line in Coconut source)
                item = _coconut_match_set_name_item  #170 (line in Coconut source)

                return _coconut_tail_call_of(withErrorMessage(  #170 (line in Coconut source)
                    f"In expr '$for({show(items)})$'", _value_of(items, context, item)  #171 (line in Coconut source)
                    ).__bind__)(_coconut_partial(_each, show(items), body, separator, context, item))  #172 (line in Coconut source)

        if not _coconut_match_check_0:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("context" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("item" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #173 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("context")  #173 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("item")  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, Partial):  #173 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_18, Partial, 'Partial', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_temp_19  #173 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_temp_20  #173 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #173 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_21[0]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_0 = True  #173 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #173 (line in Coconut source)
                        _coconut_match_check_0 = None  #173 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, Partial, 'Partial', 1, ())  #173 (line in Coconut source)
            if _coconut_match_check_0:  #173 (line in Coconut source)
                path = _coconut_match_set_name_path  #173 (line in Coconut source)
                context = _coconut_match_set_name_context  #173 (line in Coconut source)
                item = _coconut_match_set_name_item  #173 (line in Coconut source)

                return _coconut_tail_call_of(withErrorMessage)(  #173 (line in Coconut source)
                    f"In expr '$partial({show(path)})$'",  #174 (line in Coconut source)
                    _text_of(f"partial expr '{show(path)}'", path, context, item).__bind__(  #175 (line in Coconut source)
                        lambda found: withErrorMessage(  #176 (line in Coconut source)
                            f"In inclusion of '$partial({show(path)})$'",  #177 (line in Coconut source)
                            loadBody(fromFilePath(found)).__bind__(  #178 (line in Coconut source)
                                lambda tpl: applyTemplate(tpl, context, item).__fmap__(((lambda _coconut_obj: _coconut_obj.itemBody) if TYPE_CHECKING else _coconut.operator.attrgetter("itemBody")))))))  #179 (line in Coconut source)

        if not _coconut_match_check_0:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 3:  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_0 = True  #184 (line in Coconut source)
            if _coconut_match_check_0:  #184 (line in Coconut source)

                return _coconut_tail_call_of(Compiler.__fail__)(  #184 (line in Coconut source)
                    "Hakyll.Web.Template.applyTemplate: template not fully trimmed.")  #185 (line in Coconut source)



        if not _coconut_match_check_0:  #151 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _element', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #151 (line in Coconut source)




if TYPE_CHECKING:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    def _tell_failure(condition: TemplateExpr, errors: T.Any) -> Compiler[Unit]:  #189 (line in Coconut source)
        """Why an if's condition isn't true, unless that's only that there's no such field."""  #189 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #189 (line in Coconut source)
            if _coconut.isinstance(errors, _coconut.unhandled_data_type(CompilationNoResult, 1)[0] or CompilationNoResult) or _coconut.isinstance(errors, _coconut.unhandled_data_type(CompilationFailure, 1)[0] or CompilationFailure):  #189 (line in Coconut source)
                pass  #189 (line in Coconut source)
            else:  #189 (line in Coconut source)
                _coconut.match_must_be_total(errors)  #189 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, CompilationNoResult, 'CompilationNoResult', 1)  # type: _coconut_matched_fields  #192 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, CompilationFailure, 'CompilationFailure', 1)  # type: _coconut_matched_fields  #193 (line in Coconut source)
        if _coconut.isinstance(errors, CompilationNoResult):  #192 (line in Coconut source)
            return Compiler.__pure__(())  #192 (line in Coconut source)
        if _coconut.isinstance(errors, CompilationFailure):  #193 (line in Coconut source)
            messages = _coconut.data_fields_tuple(_coconut.fields_of(CompilationFailure)(errors))[0]  #193 (line in Coconut source)
            return compilerDebugEntries(  #193 (line in Coconut source)
                "Hakyll.Web.Template.applyTemplate: [ERROR] in 'if' condition on expr "  #194 (line in Coconut source)
                + f"'{show(condition)}':",  #195 (line in Coconut source)
                messages)  #196 (line in Coconut source)


        raise _coconut.NotImplementedError  #189 (line in Coconut source)
else:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    @_coconut_match_params('2 condition, errors', {"condition": 'TemplateExpr', "errors": 'T.Any', "return": 'Compiler[Unit]'})  #189 (line in Coconut source)
    def _tell_failure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)
        """Why an if's condition isn't true, unless that's only that there's no such field."""  #189 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #189 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #189 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
        if not _coconut_match_check_1:  #192 (line in Coconut source)
            if _coconut_match_args_len == 2:  #192 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, CompilationNoResult):  #192 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, CompilationNoResult, 'CompilationNoResult', 1)  # type: _coconut_matched_fields  #192 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_1 = True  #192 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #192 (line in Coconut source)
                        _coconut_match_check_1 = None  #192 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_22, CompilationNoResult, 'CompilationNoResult', 1, ())  #192 (line in Coconut source)
            if _coconut_match_check_1:  #192 (line in Coconut source)

                return _coconut_tail_call_of(Compiler.__pure__)(())  #192 (line in Coconut source)

        if not _coconut_match_check_1:  #193 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("condition" not in _coconut_match_kwargs):  #193 (line in Coconut source)
                _coconut_match_set_name_condition = _coconut_match_args[0]  #193 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, CompilationFailure):  #193 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, CompilationFailure, 'CompilationFailure', 1)  # type: _coconut_matched_fields  #193 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #193 (line in Coconut source)
                        _coconut_match_set_name_messages = _coconut_match_temp_25[0]  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_1 = True  #193 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #193 (line in Coconut source)
                        _coconut_match_check_1 = None  #193 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, CompilationFailure, 'CompilationFailure', 1, ())  #193 (line in Coconut source)
            if _coconut_match_check_1:  #193 (line in Coconut source)
                condition = _coconut_match_set_name_condition  #193 (line in Coconut source)
                messages = _coconut_match_set_name_messages  #193 (line in Coconut source)

                return _coconut_tail_call_of(compilerDebugEntries)(  #193 (line in Coconut source)
                    "Hakyll.Web.Template.applyTemplate: [ERROR] in 'if' condition on expr "  #194 (line in Coconut source)
                    + f"'{show(condition)}':",  #195 (line in Coconut source)
                    messages)  #196 (line in Coconut source)



        if not _coconut_match_check_1:  #189 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tell_failure', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #189 (line in Coconut source)




if TYPE_CHECKING:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def _each(name: str, body: _coconut.typing.Sequence[TemplateElement], separator: Maybe[_coconut.typing.Sequence[TemplateElement]], context: Context[T.Any], item: Item[T.Any], value: ContextField) -> Compiler[str]:  #200 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #200 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(EmptyField, 0)[0] or EmptyField) or _coconut.isinstance(value, _coconut.unhandled_data_type(StringField, 1)[0] or StringField) or _coconut.isinstance(value, _coconut.unhandled_data_type(ListField, 2)[0] or ListField):  #200 (line in Coconut source)
                pass  #200 (line in Coconut source)
            else:  #200 (line in Coconut source)
                _coconut.match_must_be_total(value)  #200 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, EmptyField, 'EmptyField', 0)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, StringField, 'StringField', 1)  # type: _coconut_matched_fields  #212 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, ListField, 'ListField', 2)  # type: _coconut_matched_fields  #215 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(EmptyField, _coconut.typing.cast(EmptyField, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #209 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_1):  #209 (line in Coconut source)
            return _expected(  #209 (line in Coconut source)
                "list", "boolean", f"loop expr '{name}'")  #210 (line in Coconut source)
        if _coconut.isinstance(value, StringField):  #212 (line in Coconut source)
            return _expected(  #212 (line in Coconut source)
                "list", "string", f"loop expr '{name}'")  #213 (line in Coconut source)
        if _coconut.isinstance(value, ListField):  #221 (line in Coconut source)
            inner = _coconut.data_fields_tuple(_coconut.fields_of(ListField)(value))[0]  #221 (line in Coconut source)
            items = _coconut.data_fields_tuple(_coconut.fields_of(ListField)(value))[1]  #221 (line in Coconut source)
            return withErrorMessage(  #222 (line in Coconut source)
                f"In loop context of '$for({name})$'",  #223 (line in Coconut source)
                ((maybe)(Compiler.__pure__(""), _coconut_complex_partial(_filled, {1: context, 2: item}, 3, ()), separator)).__bind__(  #224 (line in Coconut source)
                    lambda between: asCompiler(mapM(_coconut_partial(_filled, body, inner), items)).__fmap__(  #225 (line in Coconut source)
                        between.join)))  #226 (line in Coconut source)


        raise _coconut.NotImplementedError  #200 (line in Coconut source)
else:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('6 name, body, separator, context, item, value', {"name": 'str', "body": '_coconut.typing.Sequence[TemplateElement]', "separator": 'Maybe[_coconut.typing.Sequence[TemplateElement]]', "context": 'Context[T.Any]', "item": 'Item[T.Any]', "value": 'ContextField', "return": 'Compiler[str]'})  #200 (line in Coconut source)
    def _each(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        if not _coconut_match_check_2:  #209 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("name" not in _coconut_match_kwargs):  #209 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #209 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[5]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, EmptyField):  #209 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, EmptyField, 'EmptyField', 0)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_2 = True  #209 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #209 (line in Coconut source)
                        _coconut_match_check_2 = None  #209 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_26, EmptyField, 'EmptyField', 0, ())  #209 (line in Coconut source)
            if _coconut_match_check_2:  #209 (line in Coconut source)
                name = _coconut_match_set_name_name  #209 (line in Coconut source)

                return _coconut_tail_call_of(_expected)(  #209 (line in Coconut source)
                    "list", "boolean", f"loop expr '{name}'")  #210 (line in Coconut source)

        if not _coconut_match_check_2:  #212 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("name" not in _coconut_match_kwargs):  #212 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #212 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[5]  #212 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, StringField):  #212 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, StringField, 'StringField', 1)  # type: _coconut_matched_fields  #212 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #212 (line in Coconut source)
                        if not _coconut_match_kwargs:  #212 (line in Coconut source)
                            _coconut_match_check_2 = True  #212 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #212 (line in Coconut source)
                        _coconut_match_check_2 = None  #212 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_28, StringField, 'StringField', 1, ())  #212 (line in Coconut source)
            if _coconut_match_check_2:  #212 (line in Coconut source)
                name = _coconut_match_set_name_name  #212 (line in Coconut source)

                return _coconut_tail_call_of(_expected)(  #212 (line in Coconut source)
                    "list", "string", f"loop expr '{name}'")  #213 (line in Coconut source)

        if not _coconut_match_check_2:  #215 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (_coconut_match_args_len == 6) and ("name" not in _coconut_match_kwargs) and ("body" not in _coconut_match_kwargs) and ("separator" not in _coconut_match_kwargs) and ("context" not in _coconut_match_kwargs) and ("item" not in _coconut_match_kwargs):  #215 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #215 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_args[1]  #215 (line in Coconut source)
                _coconut_match_set_name_separator = _coconut_match_args[2]  #215 (line in Coconut source)
                _coconut_match_set_name_context = _coconut_match_args[3]  #215 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_args[4]  #215 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[5]  #215 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, ListField):  #215 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, ListField, 'ListField', 2)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #215 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_31[0]  #215 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_31[1]  #215 (line in Coconut source)
                        if not _coconut_match_kwargs:  #215 (line in Coconut source)
                            _coconut_match_check_2 = True  #215 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #215 (line in Coconut source)
                        _coconut_match_check_2 = None  #215 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_30, ListField, 'ListField', 2, ())  #215 (line in Coconut source)
            if _coconut_match_check_2:  #215 (line in Coconut source)
                name = _coconut_match_set_name_name  #215 (line in Coconut source)
                body = _coconut_match_set_name_body  #215 (line in Coconut source)
                separator = _coconut_match_set_name_separator  #215 (line in Coconut source)
                context = _coconut_match_set_name_context  #215 (line in Coconut source)
                item = _coconut_match_set_name_item  #215 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #215 (line in Coconut source)
                items = _coconut_match_set_name_items  #215 (line in Coconut source)

                return _coconut_tail_call_of(withErrorMessage)(  #222 (line in Coconut source)
                    f"In loop context of '$for({name})$'",  #223 (line in Coconut source)
                    ((maybe)(Compiler.__pure__(""), _coconut_complex_partial(_filled, {1: context, 2: item}, 3, ()), separator)).__bind__(  #224 (line in Coconut source)
                        lambda between: asCompiler(mapM(_coconut_partial(_filled, body, inner), items)).__fmap__(  #225 (line in Coconut source)
                            between.join)))  #226 (line in Coconut source)



        if not _coconut_match_check_2:  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _each', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #200 (line in Coconut source)




if TYPE_CHECKING:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    def _value_of(expr: TemplateExpr, context: Context[T.Any], item: Item[T.Any]) -> Compiler[ContextField]:  #232 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #232 (line in Coconut source)
            if _coconut.isinstance(expr, _coconut.unhandled_data_type(StringLiteral, 1)[0] or StringLiteral) or _coconut.isinstance(expr, _coconut.unhandled_data_type(Ident, 1)[0] or Ident) or _coconut.isinstance(expr, _coconut.unhandled_data_type(Call, 2)[0] or Call):  #232 (line in Coconut source)
                pass  #232 (line in Coconut source)
            else:  #232 (line in Coconut source)
                _coconut.match_must_be_total(expr)  #232 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, StringLiteral, 'StringLiteral', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Ident, 'Ident', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Call, 'Call', 2)  # type: _coconut_matched_fields  #240 (line in Coconut source)
        if _coconut.isinstance(expr, StringLiteral):  #238 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(StringLiteral)(expr))[0]  #238 (line in Coconut source)
            return Compiler.__pure__(StringField(text))  #238 (line in Coconut source)
        if _coconut.isinstance(expr, Ident):  #239 (line in Coconut source)
            _coconut_case_key_0 = _coconut.data_fields_tuple(_coconut.fields_of(Ident)(expr))[0]  #239 (line in Coconut source)
            return _field_of(_coconut_case_key_0, [], context, item)  #239 (line in Coconut source)
        if _coconut.isinstance(expr, Call):  #240 (line in Coconut source)
            _coconut_case_key_1 = _coconut.data_fields_tuple(_coconut.fields_of(Call)(expr))[0]  #240 (line in Coconut source)
            args = _coconut.data_fields_tuple(_coconut.fields_of(Call)(expr))[1]  #240 (line in Coconut source)
            return asCompiler(mapM(  #240 (line in Coconut source)
                lambda arg: _text_of(f"argument '{show(arg)}'", arg, context, item), args  #241 (line in Coconut source)
                )).__bind__(lambda texts: _field_of(_coconut_case_key_1, list(texts), context, item))  #242 (line in Coconut source)


        raise _coconut.NotImplementedError  #232 (line in Coconut source)
else:  #232 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    @_coconut_match_params('1 expr, context, item', {"expr": 'TemplateExpr', "context": 'Context[T.Any]', "item": 'Item[T.Any]', "return": 'Compiler[ContextField]'})  #232 (line in Coconut source)
    def _value_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #232 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #232 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #232 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #232 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #232 (line in Coconut source)
        if not _coconut_match_check_3:  #238 (line in Coconut source)
            if _coconut_match_args_len == 3:  #238 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, StringLiteral):  #238 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, StringLiteral, 'StringLiteral', 1)  # type: _coconut_matched_fields  #238 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #238 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_33[0]  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  #238 (line in Coconut source)
                            _coconut_match_check_3 = True  #238 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #238 (line in Coconut source)
                        _coconut_match_check_3 = None  #238 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_32, StringLiteral, 'StringLiteral', 1, ())  #238 (line in Coconut source)
            if _coconut_match_check_3:  #238 (line in Coconut source)
                text = _coconut_match_set_name_text  #238 (line in Coconut source)

                return _coconut_tail_call_of(Compiler.__pure__)(StringField(text))  #238 (line in Coconut source)

        if not _coconut_match_check_3:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("context" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("item" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #239 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("context")  #239 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("item")  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Ident):  #239 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_34, Ident, 'Ident', 1)  # type: _coconut_matched_fields  #239 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_temp_35  #239 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_temp_36  #239 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #239 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_37[0]  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_3 = True  #239 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #239 (line in Coconut source)
                        _coconut_match_check_3 = None  #239 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_34, Ident, 'Ident', 1, ())  #239 (line in Coconut source)
            if _coconut_match_check_3:  #239 (line in Coconut source)
                key = _coconut_match_set_name_key  #239 (line in Coconut source)
                context = _coconut_match_set_name_context  #239 (line in Coconut source)
                item = _coconut_match_set_name_item  #239 (line in Coconut source)

                return _coconut_tail_call_of(_field_of)(key, [], context, item)  #239 (line in Coconut source)

        if not _coconut_match_check_3:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("context" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("item" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #240 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("context")  #240 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("item")  #240 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Call):  #240 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_38, Call, 'Call', 2)  # type: _coconut_matched_fields  #240 (line in Coconut source)
                    _coconut_match_set_name_context = _coconut_match_temp_39  #240 (line in Coconut source)
                    _coconut_match_set_name_item = _coconut_match_temp_40  #240 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #240 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_41[0]  #240 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_41[1]  #240 (line in Coconut source)
                        if not _coconut_match_kwargs:  #240 (line in Coconut source)
                            _coconut_match_check_3 = True  #240 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #240 (line in Coconut source)
                        _coconut_match_check_3 = None  #240 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_38, Call, 'Call', 2, ())  #240 (line in Coconut source)
            if _coconut_match_check_3:  #240 (line in Coconut source)
                key = _coconut_match_set_name_key  #240 (line in Coconut source)
                args = _coconut_match_set_name_args  #240 (line in Coconut source)
                context = _coconut_match_set_name_context  #240 (line in Coconut source)
                item = _coconut_match_set_name_item  #240 (line in Coconut source)

                return _coconut_tail_call_of(asCompiler(mapM(  #240 (line in Coconut source)
                    lambda arg: _text_of(f"argument '{show(arg)}'", arg, context, item), args  #241 (line in Coconut source)
                    )).__bind__)(lambda texts: _field_of(key, list(texts), context, item))  #242 (line in Coconut source)



        if not _coconut_match_check_3:  #232 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _value_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #232 (line in Coconut source)




@_coconut_tco  #245 (line in Coconut source)
def _field_of(  #245 (line in Coconut source)
    key: TemplateKey,  #246 (line in Coconut source)
    args: _coconut.typing.Sequence[str],  #247 (line in Coconut source)
    context: Context[T.Any],  #248 (line in Coconut source)
    item: Item[T.Any]  #249 (line in Coconut source)
    ) -> Compiler[ContextField]:  #250 (line in Coconut source)
    return _coconut_tail_call_of(asCompiler)(  #250 (line in Coconut source)
        context.__mappend__(missingField).unContext(key, args, item))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field_of)  #245 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def _text_of(  #255 (line in Coconut source)
    what: str,  #256 (line in Coconut source)
    expr: TemplateExpr,  #257 (line in Coconut source)
    context: Context[T.Any],  #258 (line in Coconut source)
    item: Item[T.Any]  #259 (line in Coconut source)
    ) -> Compiler[str]:  #260 (line in Coconut source)
    return _coconut_tail_call_of(_value_of(expr, context, item).__bind__)(_coconut_partial(_as_text, what))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_of)  #255 (line in Coconut source)


if TYPE_CHECKING:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    def _as_text(what: str, value: ContextField) -> Compiler[str]:  #264 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #264 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(StringField, 1)[0] or StringField) or _coconut.isinstance(value, _coconut.unhandled_data_type(EmptyField, 0)[0] or EmptyField) or _coconut.isinstance(value, _coconut.unhandled_data_type(ListField, 2)[0] or ListField):  #264 (line in Coconut source)
                pass  #264 (line in Coconut source)
            else:  #264 (line in Coconut source)
                _coconut.match_must_be_total(value)  #264 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, StringField, 'StringField', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, EmptyField, 'EmptyField', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, ListField, 'ListField', 2)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        if _coconut.isinstance(value, StringField):  #266 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(StringField)(value))[0]  #266 (line in Coconut source)
            return Compiler.__pure__(text)  #266 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(EmptyField, _coconut.typing.cast(EmptyField, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #267 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_2):  #267 (line in Coconut source)
            return _expected("string", "boolean", what)  #267 (line in Coconut source)
        if _coconut.isinstance(value, ListField):  #268 (line in Coconut source)
            return _expected("string", "list", what)  #268 (line in Coconut source)


        raise _coconut.NotImplementedError  #264 (line in Coconut source)
else:  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    @_coconut_match_params('2 what, value', {"what": 'str', "value": 'ContextField', "return": 'Compiler[str]'})  #264 (line in Coconut source)
    def _as_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #264 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #264 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #264 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #264 (line in Coconut source)
        if not _coconut_match_check_4:  #266 (line in Coconut source)
            if _coconut_match_args_len == 2:  #266 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, StringField):  #266 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, StringField, 'StringField', 1)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #266 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_43[0]  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_4 = True  #266 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #266 (line in Coconut source)
                        _coconut_match_check_4 = None  #266 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_42, StringField, 'StringField', 1, ())  #266 (line in Coconut source)
            if _coconut_match_check_4:  #266 (line in Coconut source)
                text = _coconut_match_set_name_text  #266 (line in Coconut source)

                return _coconut_tail_call_of(Compiler.__pure__)(text)  #266 (line in Coconut source)

        if not _coconut_match_check_4:  #267 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("what" not in _coconut_match_kwargs):  #267 (line in Coconut source)
                _coconut_match_set_name_what = _coconut_match_args[0]  #267 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, EmptyField):  #267 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, EmptyField, 'EmptyField', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #267 (line in Coconut source)
                        if not _coconut_match_kwargs:  #267 (line in Coconut source)
                            _coconut_match_check_4 = True  #267 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #267 (line in Coconut source)
                        _coconut_match_check_4 = None  #267 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_44, EmptyField, 'EmptyField', 0, ())  #267 (line in Coconut source)
            if _coconut_match_check_4:  #267 (line in Coconut source)
                what = _coconut_match_set_name_what  #267 (line in Coconut source)

                return _coconut_tail_call_of(_expected)("string", "boolean", what)  #267 (line in Coconut source)

        if not _coconut_match_check_4:  #268 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("what" not in _coconut_match_kwargs):  #268 (line in Coconut source)
                _coconut_match_set_name_what = _coconut_match_args[0]  #268 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1]  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, ListField):  #268 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, ListField, 'ListField', 2)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_4 = True  #268 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #268 (line in Coconut source)
                        _coconut_match_check_4 = None  #268 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_46, ListField, 'ListField', 2, ())  #268 (line in Coconut source)
            if _coconut_match_check_4:  #268 (line in Coconut source)
                what = _coconut_match_set_name_what  #268 (line in Coconut source)

                return _coconut_tail_call_of(_expected)("string", "list", what)  #268 (line in Coconut source)



        if not _coconut_match_check_4:  #264 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_text', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #264 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #272 (line in Coconut source)

@do  #271 (line in Coconut source)
async def loadAndApplyTemplate(  #272 (line in Coconut source)
    name: _coconut.typing.Union[Identifier, str],  #273 (line in Coconut source)
    context: Context[_coconut_typevar_A_1],  #274 (line in Coconut source)
    item: Item[_coconut_typevar_A_1]  #275 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #276 (line in Coconut source)
    """
    loadAndApplyTemplate :: Identifier -> Context a -> Item a -> Compiler (Item String)
    -- with a template that's an item, which templateBodyCompiler makes
    """  #280 (line in Coconut source)
    tpl = await loadBody(asIdentifier(name), Template)  #281 (line in Coconut source)
    return applyTemplate(tpl, context, item)  #282 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(loadAndApplyTemplate)  #271 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def applyAsTemplate(context: Context[str], item: Item[str]) -> Compiler[Item[str]]:  #285 (line in Coconut source)
    """
    applyAsTemplate :: Context String -> Item String -> Compiler (Item String)
    -- fills in an item that's a template itself
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(compileTemplateItem(item).__bind__)(lambda tpl: applyTemplate(tpl, context, item))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyAsTemplate)  #285 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def unsafeReadTemplateFile(path: str) -> Compiler[Template]:  #293 (line in Coconut source)
    """
    unsafeReadTemplateFile :: FilePath -> Compiler Template
    -- from anywhere, without noticing if it changes
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(unsafeCompiler(readFile(path)).__bind__)(_coconut_partial(_compiled, fromFilePath(path)))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeReadTemplateFile)  #293 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def embedTemplate(path: str) -> Template:  #301 (line in Coconut source)
    """
    embedTemplate :: FilePath -> Q Exp
    -- a template from a file, which is read when this is called
    """  #305 (line in Coconut source)
    with open(path, encoding="utf-8") as file:  #306 (line in Coconut source)
        text = file.read()  #307 (line in Coconut source)
    _coconut_case_match_to_1 = parseTemplateElemsFile(path, text)  #308 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #309 (line in Coconut source)
    if TYPE_CHECKING:  #309 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #309 (line in Coconut source)
        _coconut_match_set_name_elements = _coconut_sentinel  #309 (line in Coconut source)
        elements = _coconut_sentinel  #309 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right):  #309 (line in Coconut source)
        _coconut_match_temp_48 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #309 (line in Coconut source)
        if _coconut_match_temp_48 is not None:  #309 (line in Coconut source)
            _coconut_match_set_name_elements = _coconut_match_temp_48[0]  #309 (line in Coconut source)
            _coconut_case_match_check_1 = True  #309 (line in Coconut source)
    if _coconut_case_match_check_1:  #309 (line in Coconut source)
        elements = _coconut_match_set_name_elements  #309 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #309 (line in Coconut source)
        return _coconut_tail_call_of(template)(path, elements)  #310 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #311 (line in Coconut source)
        if TYPE_CHECKING:  #311 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #311 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_sentinel  #311 (line in Coconut source)
            message = _coconut_sentinel  #311 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left):  #311 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #311 (line in Coconut source)
            if _coconut_match_temp_49 is not None:  #311 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_49[0]  #311 (line in Coconut source)
                _coconut_case_match_check_1 = True  #311 (line in Coconut source)
        if _coconut_case_match_check_1:  #311 (line in Coconut source)
            message = _coconut_match_set_name_message  #311 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #311 (line in Coconut source)
            raise ValueError(message)  #312 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #308 (line in Coconut source)
        if TYPE_CHECKING:  #308 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #308 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #308 (line in Coconut source)
                _coconut.match_already_handled()  #308 (line in Coconut source)
            else:  #308 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #308 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #308 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(embedTemplate)  #301 (line in Coconut source)


__all__ = [  #315 (line in Coconut source)
    "Call",  #316 (line in Coconut source)
    "Chunk",  #317 (line in Coconut source)
    "Escaped",  #318 (line in Coconut source)
    "Expr",  #319 (line in Coconut source)
    "For",  #320 (line in Coconut source)
    "Ident",  #321 (line in Coconut source)
    "If",  #322 (line in Coconut source)
    "Partial",  #323 (line in Coconut source)
    "StringLiteral",  #324 (line in Coconut source)
    "TemplateElement",  #325 (line in Coconut source)
    "TemplateExpr",  #326 (line in Coconut source)
    "TemplateKey",  #327 (line in Coconut source)
    "TrimL",  #328 (line in Coconut source)
    "TrimR",  #329 (line in Coconut source)
    "parseTemplateElemsFile",  #330 (line in Coconut source)
    "templateElems",  #331 (line in Coconut source)
    "trim",  #332 (line in Coconut source)
    "Template",  #333 (line in Coconut source)
    "template",  #334 (line in Coconut source)
    "readTemplate",  #335 (line in Coconut source)
    "compileTemplateItem",  #336 (line in Coconut source)
    "templateBodyCompiler",  #337 (line in Coconut source)
    "templateCompiler",  #338 (line in Coconut source)
    "applyTemplate",  #339 (line in Coconut source)
    "loadAndApplyTemplate",  #340 (line in Coconut source)
    "applyAsTemplate",  #341 (line in Coconut source)
    "unsafeReadTemplateFile",  #342 (line in Coconut source)
    "embedTemplate"]  #343 (line in Coconut source)
